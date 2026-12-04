"""Prepare reproducible chat sample identifiers without exporting learner text."""
import csv
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def read_csv(path):
    with path.open(encoding='utf-8-sig', newline='') as stream:
        return list(csv.DictReader(stream))


def sample_ids():
    data = ROOT / 'data'
    roster = {r['ma_hv']: r['nhom_lop'] for r in read_csv(data / '01_learners.csv')}
    clean = {u for u, group in roster.items() if group not in {'dev', 'labcoach-k3'}}
    rows = [r for r in read_csv(data / '05_tutor_chat.csv') if r['ma_hv'] in clean]
    ids = sorted(r['ma_tin'] for r in rows)
    if len(ids) != len(set(ids)):
        raise ValueError('Duplicate message IDs')
    return random.Random(20).sample(ids, 300)


if __name__ == '__main__':
    result = sample_ids()
    sheet = read_csv(ROOT / 'data' / 'hand_label_sheet.csv')
    print(f'Seed: 20; filtered sample: {len(result)}; unique: {len(set(result))}')
    print(f'Hand-review sheet: {len(sheet)} rows; finalized: '
          f'{sum(bool(r["nhan_chot"].strip()) for r in sheet)}')
    print(f'Overlap between sample and hand-review sheet: '
          f'{len(set(result) & {r["ma_tin"] for r in sheet})}')
