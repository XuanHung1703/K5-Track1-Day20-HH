"""Cross-check the ten video pairs with an independent interval sweep."""

import re
from collections import defaultdict
from decimal import Decimal

from chat_sample import ROOT, read_csv
from preclass import END, START, day, summarize


def audit():
    worksheet = (ROOT / 'work/analysis/video-hand-check.md').read_text(encoding='utf-8')
    pairs = re.findall(r'\|\s*`(HV[0-9A-F]+)`\s*\|\s*`([^\x60]+)`\s*\|', worksheet)
    assert len(pairs) == len(set(pairs)) == 10, 'Expected ten unique pairs in the worksheet'
    events = defaultdict(list)
    sample = set(pairs)
    for row in read_csv(ROOT / 'data/04_video_events.csv'):
        key = row['ma_hv'], row['video']
        if key in sample and START <= day(row) <= END:
            events[key].append(row)
    durations = {r['video']: Decimal(r['do_dai_giay']) for r in read_csv(ROOT / 'data/03_videos.csv')
                 if r['do_dai_giay']}
    machine = {(r['learner'], r['video']): r for r in summarize(ROOT / 'data')['manual_review']}
    assert machine.keys() == sample, 'Worksheet and metric sample differ'
    for key in pairs:
        duration = durations[key[1]]
        changes = defaultdict(int)
        for event in events[key]:
            if event['su_kien'] != 'video_segments_flushed':
                continue
            for span in filter(None, event['cac_doan_da_xem'].split(';')):
                start, end = map(Decimal, span.split('-'))
                start, end = max(Decimal(0), start), min(duration, end)
                if end > start:
                    changes[start] += 1
                    changes[end] -= 1
        active = 0
        seconds = last = Decimal(0)
        for time, change in sorted(changes.items()):
            if active > 0:
                seconds += time - last
            active += change
            last = time
        complete = seconds >= duration * Decimal('0.9')
        ended = any(row['su_kien'] == 'video_ended' for row in events[key])
        original = machine[key]
        agrees = complete == original['machine'] and abs(float(seconds / duration) - original['coverage']) <= 0.000001
        yield key, seconds, duration, complete, ended, agrees


if __name__ == '__main__':
    rows = list(audit())
    for i, (_, seconds, duration, complete, ended, agrees) in enumerate(rows, start=1):
        print(f'| {i} | {seconds:f} / {duration:f} | {seconds / duration:.2%} | '
              f'{"Yes" if complete else "No"} | {"Yes" if ended else "No"} | {"Yes" if agrees else "No"} |')
    print(f'Agrees with dashboard: {sum(row[-1] for row in rows)}/{len(rows)}')
