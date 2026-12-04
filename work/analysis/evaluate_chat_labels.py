"""Compare AI predictions with the paired worksheet once consensus exists."""

from collections import Counter

from chat_sample import ROOT, read_csv

LABELS = ('coc_loc', 'ngoai_bai', 'bam_nut', 'dap_ngan', 'tu_hoi', 'hoi_sau', 'neu_y_rieng')
FOLDER = ROOT / 'work/3-labeling'


def evaluate(sheet, predictions):
    ids = [row['ma_tin'] for row in sheet]
    predicted = {row['ma_tin']: row['nhan_A'] for row in predictions}
    if len(set(ids)) != len(ids) or set(predicted) != set(ids) or len(predicted) != len(predictions):
        raise ValueError('The worksheet and prediction files must have the same unique message IDs')
    if set(predicted.values()) - set(LABELS):
        raise ValueError('Unknown model label')

    first = 'nhan_nguoi_1'
    second = 'nhan_nguoi_2'
    consensus = 'nhan_chot'
    for row in sheet:
        for field in (first, second, consensus):
            row[field] = row[field].strip()
            if row[field] and row[field] not in LABELS:
                raise ValueError(f'Unknown label at {row["ma_tin"]} in {field}')
    pairs = [row for row in sheet if row[first] and row[second]]
    finalized = [row for row in pairs if row[consensus]]
    if len(pairs) != len(sheet) or len(finalized) != len(sheet):
        print(f'Paired human labels: {len(pairs)}/{len(sheet)}; consensus: {len(finalized)}/{len(sheet)}')
        print('Agreement is pending until every message has two human labels and a consensus label.')
        return

    print('Label provenance must be verified separately. The current worksheet contains AI-generated labels.')
    print(f'Agreement between worksheet columns: {sum(row[first] == row[second] for row in pairs)}/{len(pairs)}')
    correct = sum(row[consensus] == predicted[row['ma_tin']] for row in finalized)
    print(f'AI v1 vs consensus: {correct}/{len(finalized)}')
    confusion = Counter((row[consensus], predicted[row['ma_tin']]) for row in finalized)
    print('consensus / predicted,' + ','.join(LABELS))
    for expected in LABELS:
        print(expected + ',' + ','.join(str(confusion[expected, actual]) for actual in LABELS))
    print('Disagreements (ID, consensus, prediction):')
    for row in finalized:
        actual = predicted[row['ma_tin']]
        if actual != row[consensus]:
            print(f'{row["ma_tin"]},{row[consensus]},{actual}')


if __name__ == '__main__':
    evaluate(read_csv(FOLDER / 'hand-labels.csv'), read_csv(FOLDER / 'model-hand-v1.csv'))
