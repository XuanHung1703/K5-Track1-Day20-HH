"""Label four profiles locally and compare predictions with exploratory AI labels."""

import json
import re
from collections import Counter

import sklearn
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, f1_score
from sklearn.model_selection import GroupShuffleSplit
from sklearn.pipeline import make_pipeline

from chat_sample import ROOT, read_csv
from preclass import button_proxy
from segments import calculate


def model_input(row):
    return ' | '.join((row['kenh'], row['kieu'], row['cau_hoc_vien_viet'],
                       row['loi_ai_dang_duoc_tra_loi']))


def fit_and_predict(train, candidates):
    model = make_pipeline(TfidfVectorizer(analyzer='char', ngram_range=(2, 4), sublinear_tf=True),
                          LogisticRegression(max_iter=1000, class_weight='balanced', random_state=20))
    model.fit([model_input(row) for row, _ in train], [label for _, label in train])
    predictions = model.predict([model_input(row) for row in candidates])
    return ['bam_nut' if button_proxy(row) else str(label) for row, label in zip(candidates, predictions)]


def score(target, prediction):
    return {'matches': sum(a == b for a, b in zip(target, prediction)),
            'accuracy': round(accuracy_score(target, prediction), 4),
            'macro_f1': round(f1_score(target, prediction, average='macro', zero_division=0), 4)}


def summarize():
    profiles = calculate(include_profiles=True, include_profile_messages=True)
    profile_learners = {row['ma_hv'] for p in profiles for row in p['messages']}
    source = {row['ma_tin']: row for row in read_csv(ROOT / 'data/05_tutor_chat.csv')}
    labels = read_csv(ROOT / 'work/3-labeling/labels.csv')
    examples = [(source[row['ma_tin']], row['nhan_A']) for row in labels
                if source[row['ma_tin']]['ma_hv'] not in profile_learners]
    groups = [row['ma_hv'] for row, _ in examples]
    train_idx, test_idx = next(GroupShuffleSplit(n_splits=1, test_size=0.25, random_state=20)
                               .split(examples, groups=groups))
    train, holdout = ([examples[i] for i in idx] for idx in (train_idx, test_idx))
    assert {groups[i] for i in train_idx}.isdisjoint(groups[i] for i in test_idx)
    holdout_rows, target = zip(*holdout)
    most_common = Counter(label for _, label in train).most_common(1)[0][0]
    evidence = {'sklearn': sklearn.__version__, 'seed': 20, 'train': len(train),
                'holdout': len(holdout), 'holdout_labels': dict(Counter(target)),
                'baseline': score(target, [most_common] * len(target)),
                'classifier': score(target, fit_and_predict(train, holdout_rows))}

    messages = [row for p in profiles for row in p['messages']]
    predictions = dict(zip((row['ma_tin'] for row in messages), fit_and_predict(examples, messages)))
    refusal = re.compile(r'ngoài (?:phạm vi|bài)|không (?:thể )?trả lời', re.IGNORECASE)
    for profile in profiles:
        rows = profile.pop('messages')
        profile['predicted'] = dict(Counter(predictions[row['ma_tin']] for row in rows))
        profile['five_response_checks'] = [
            {'id': row['ma_tin'], 'present': bool(row['cau_ai_tra_loi'].strip()),
             'matches_refusal_pattern': bool(refusal.search(row['cau_ai_tra_loi']))}
            for row in rows[:5]
        ]
    return {'holdout_agreement_with_AI': evidence, 'profiles': profiles,
            'predictions_by_message': predictions}


if __name__ == '__main__':
    print(json.dumps(summarize(), ensure_ascii=True, indent=2))
