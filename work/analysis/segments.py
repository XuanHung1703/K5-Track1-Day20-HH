"""Compute descriptive segments without exporting learners' message text."""
import csv
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

from preclass import START, END, EXCLUDED, activity_days, button_proxy, coverage, day

ROOT = Path(__file__).resolve().parents[2]


def calculate():
    raw = {}
    for path in sorted((ROOT / 'data').glob('0*.csv')):
        with path.open(encoding='utf-8-sig', newline='') as f:
            raw[path.name[:2]] = list(csv.DictReader(f))
    groups = {r['ma_hv']: r['nhom_lop'] for r in raw['01']}
    clean = {u for u, g in groups.items() if g not in EXCLUDED}
    data = {k: [r for r in raw[k] if r['ma_hv'] in clean and START <= day(r) <= END]
            for k in ('02', '04', '05', '07', '08')}
    active = activity_days(data)
    other_chat = Counter(r['ma_hv'] for r in data['05'] if not button_proxy(r))
    reply = Counter(r['ma_hv'] for r in data['05'] if r['kenh'] == 'video_discussion_reply')
    writes = Counter(r['ma_hv'] for r in data['07'] if r['che_do'] == 'viet' and r['hoc_vien_viet'].strip())
    duration = {r['video']: float(r['do_dai_giay']) if r['do_dai_giay'] else None for r in raw['03']}
    spans = defaultdict(list)
    for r in data['04']:
        pair = (r['ma_hv'], r['video'])
        spans[pair]
        if r['su_kien'] == 'video_segments_flushed':
            spans[pair].extend((float(a), float(b)) for a, b in re.findall(r'(\d+(?:\.\d+)?)-(\d+(?:\.\d+)?)', r['cac_doan_da_xem']))
    completed = Counter(u for (u, v), intervals in spans.items() if (coverage(intervals, duration.get(v)) or 0) >= .9)
    result = {}
    members = defaultdict(list)
    for u, dates in active.items():
        if len(dates) >= 3 and (other_chat[u] >= 3 or writes[u] >= 1):
            name = 'Chủ động tiềm năng'
        elif len(dates) >= 2:
            name = 'Quay lại'
        else:
            name = 'Một ngày'
        members[name].append(u)
    for name, users in members.items():
        result[name] = {'people': len(users), 'video_people': sum(completed[u] > 0 for u in users),
                        'completed_videos': sum(completed[u] for u in users),
                        'chat_people': sum(other_chat[u] > 0 for u in users),
                        'chat_nonbutton': sum(other_chat[u] for u in users),
                        'reply_messages': sum(reply[u] for u in users),
                        'notebook_people': sum(writes[u] > 0 for u in users),
                        'notebook_entries': sum(writes[u] for u in users)}
    return result


if __name__ == '__main__':
    results = calculate()
    print(json.dumps(results, ensure_ascii=True, indent=2))
