"""Reproducible descriptive metrics for the Preclass November snapshot."""
import csv
from collections import Counter, defaultdict
from datetime import date, timedelta
from pathlib import Path
import random
import re
import unicodedata

START, END = '2026-11-17', '2026-11-30'
EXCLUDED = {'dev', 'labcoach-k3'}
DAY = timedelta(days=1)


def coverage(intervals, duration):
    if not duration or duration <= 0:
        return None
    total = right = 0.0
    for a, b in sorted((max(0, a), min(duration, b)) for a, b in intervals):
        if b > max(a, right):
            total += b - max(a, right)
            right = b
    return min(1.0, total / duration)


def reached_bins(intervals, duration):
    """Tenths of a video with any observed playback, once per pair per bin."""
    return {i for i in range(10) if any(
        max(a, i * duration / 10) < min(b, (i + 1) * duration / 10)
        for a, b in intervals
    )}


def eligible_for_next_week(start, end):
    return start + 13 * DAY <= end


def day(row):
    return (row.get('thoi_diem_vn') or row.get('tao_luc_vn') or '')[:10]


def activity_days(sources):
    days = defaultdict(set)
    for key in ('02', '04', '05', '07', '08'):
        for row in sources.get(key, []):
            event = row.get('su_kien')
            if (key == '02' and event not in {'session_started', 'view_opened'}) or (
                key == '08' and event == 'so_hieu_bai_on_tap_shown'
            ):
                continue
            if day(row):
                days[row['ma_hv']].add(day(row))
    return dict(days)


def button_proxy(row):
    text = unicodedata.normalize('NFC', row['cau_hoc_vien_viet']).strip().casefold()
    return (text.startswith('giải thích giúp mình đoạn này trong bài giảng:')
            or text.rstrip('? .') == 'vì sao mình chọn sai câu này')


def summarize(data_dir: Path):
    raw = {}
    for file in sorted(data_dir.glob('0*.csv')):
        with file.open(encoding='utf-8-sig', newline='') as stream:
            raw[file.name[:2]] = list(csv.DictReader(stream))
    roster = {r['ma_hv']: r['nhom_lop'] for r in raw['01']}
    clean = {u for u, g in roster.items() if g not in EXCLUDED}
    window = {k: [r for r in raw[k] if START <= day(r) <= END and r['ma_hv'] in roster]
              for k in ('02', '04', '05', '07', '08')}
    sources = {k: [r for r in rows if r['ma_hv'] in clean] for k, rows in window.items()}
    active = activity_days(sources)
    all_active = activity_days(window)
    any_trace = {r['ma_hv'] for k in ('02', '04', '05', '06', '07', '08') for r in raw[k]}
    sessions = [r for r in sources['02'] if r['su_kien'] == 'session_started']
    session_counts = Counter(r['ma_hv'] for r in sessions)
    history = activity_days({k: [r for r in raw[k] if r['ma_hv'] in clean] for k in sources})
    raw_logged = {r['ma_hv'] for r in window['05']}
    senders = {r['ma_hv'] for r in sources['05']}
    typed = {r['ma_hv'] for r in sources['05'] if not button_proxy(r)}

    durations = {r['video']: float(r['do_dai_giay']) if r['do_dai_giay'] else None for r in raw['03']}
    segments = defaultdict(list)
    ended, opened = set(), set()
    seeks = skips = 0
    for r in sources['04']:
        pair = (r['ma_hv'], r['video'])
        segments[pair]  # Keep even open-only/ended-only pairs in the denominator.
        event = r['su_kien']
        if event == 'video_opened':
            opened.add(pair)
        elif event == 'video_ended':
            ended.add(pair)
        elif event == 'video_segments_flushed':
            for a, b in re.findall(r'(\d+(?:\.\d+)?)-(\d+(?:\.\d+)?)', r['cac_doan_da_xem']):
                segments[pair].append((float(a), float(b)))
        elif event == 'video_seeked':
            seeks += 1
            skips += r['tua_qua_cau_hoi'] == '1'
    covered = {p: c for p, spans in segments.items() if (c := coverage(spans, durations.get(p[1]))) is not None}
    complete = {p for p, c in covered.items() if c >= .9}
    viewers = {u for u, _ in covered}

    entries = [r for r in sources['07'] if r['che_do'] == 'viet' and r['hoc_vien_viet'].strip()]
    writers = {r['ma_hv'] for r in entries}
    opens = [r for r in sources['08'] if r['su_kien'] == 'so_hieu_bai_opened']
    rewrites = [r for r in sources['08'] if r['su_kien'] == 'so_hieu_bai_reviewed' and r['che_do'] == 'viet'
                and (r['lan_nho_nhan_xet'] or '0').isdigit() and int(r['lan_nho_nhan_xet'] or '0') >= 2]
    notebook_openers = {r['ma_hv'] for r in opens}
    # Evaluate a first-observed cohort from the first day with a full common source day.
    activation = {}
    for r in entries:
        u = r['ma_hv']
        first = min(history[u])
        delay = (date.fromisoformat(day(r)) - date.fromisoformat(first)).days
        if 0 <= delay <= 6:
            activation[u] = day(r)
    first = {u: date.fromisoformat(min(ds)) for u, ds in history.items() if min(ds) >= START}
    end = date.fromisoformat(END)
    a_cohort = {u for u, d in first.items() if d + 6 * DAY <= end}
    r_cohort = {u for u, d in first.items() if eligible_for_next_week(d, end)}
    returned = {u for u in r_cohort if any(7 <= (date.fromisoformat(d) - first[u]).days <= 13 for d in history[u])}

    full_day_cohort = {u for u in r_cohort if eligible_for_next_week(first[u], end - DAY)}
    positions = Counter(i for pair in covered for i in reached_bins(segments[pair], durations[pair[1]]))
    metrics = {
        'active': [len(active), len(clean)], 'sessions_only': [len(session_counts), len(clean)],
        'chat': [len(senders), len(active)], 'chat_without_button_proxy': [len(typed), len(active)],
        'video': [len(complete), len(covered)], 'notebook': [len(writers), len(active)],
        'activation': [len(a_cohort & activation.keys()), len(a_cohort)],
        'retention': [len(returned), len(r_cohort)],
        'retention_full_day': [len(returned & full_day_cohort), len(full_day_cohort)],
        'seek_guardrail': [skips, seeks],
        'video_people': [len({u for u, _ in complete}), len(viewers)],
    }
    days = [(date.fromisoformat(START) + i * DAY).isoformat() for i in range(14)]
    notebook_by_day = [[d, *(len({r['ma_hv'] for r in rows if day(r) == d}) for rows in (opens, entries, rewrites))]
                       for d in days]
    chat_grid = Counter()
    missing = 0
    for r in sources['05']:
        if not r['ngay_hoc'].isdigit() or not r['vi_tri_trong_video_giay']:
            missing += 1
            continue
        chat_grid[int(r['ngay_hoc']), int(float(r['vi_tri_trong_video_giay']) // 60)] += 1
    session_days = Counter(day(r) for r in raw['02'] if r['su_kien'] == 'session_started' and r['ma_hv'] in clean)
    session_hours = Counter(r['thoi_diem_vn'][11:13] for r in sessions)
    weekdays = Counter()
    for d in days:
        weekdays[date.fromisoformat(d).weekday()] += session_days[d]
    ai_users = {u for u, _ in complete}
    sample = random.Random(20).sample(sorted(covered), 10)
    return {
        'period': [START, END],
        'accounts': {'total': len(roster), 'groups': dict(sorted(Counter(roster.values()).items())),
                     'no_trace': len(set(roster) - any_trace), 'clean_no_trace': len(clean - any_trace),
                     'unknown_active': sum(roster[u] == '(không ghi)' for u in active),
                     'chat_rows_clean': len(sources['05']), 'chat_rows_raw': len(window['05'])},
        'rhythm': {'weekly_sessions': [sum(session_days[d] for d in week) for week in (days[:7], days[7:])],
                   'weekdays': [weekdays[i] for i in range(7)], 'hours': dict(sorted(session_hours.items()))},
        'metrics': metrics,
        'forks': {
            'N1': [metrics['chat'], [len(raw_logged), len(all_active)]],
            'N2': [metrics['active'], metrics['sessions_only']],
            'N3': [metrics['video'], [len(set(covered) & ended), len(covered)]],
            'N4': [metrics['notebook'], [len(notebook_openers), len(active)]],
            'N5': [[sum(len(ds) >= 2 for ds in active.values()), len(active)],
                   [sum(n >= 2 for n in session_counts.values()), len(active)]],
        },
        'features': {
            'video_thresholds': [[p, sum(c >= p/100 for c in covered.values())] for p in range(0, 101, 10)],
            'video_positions': [[i * 10, positions[i]] for i in range(10)],
            'video_unknown': len(segments) - len(covered), 'video_pairs_opened': len(opened),
            'ended_not_complete': len((set(covered) & ended) - complete),
            'chat_grid': [[d, m, n] for (d, m), n in sorted(chat_grid.items())], 'chat_missing': missing,
            'button_proxy_rows': sum(button_proxy(r) for r in sources['05']),
            'notebook_by_day': notebook_by_day, 'notebook_rewriters': len({r['ma_hv'] for r in rewrites}),
            'notebook_openers_who_write': [len(notebook_openers & writers), len(notebook_openers)],
            'completion_chat': [[len(ai_users & senders), len(viewers & senders)],
                                [len(ai_users - senders), len(viewers - senders)]],
        },
        'manual_review': [{'learner': u, 'video': v, 'coverage': round(covered[u, v], 6),
                           'machine': (u, v) in complete} for u, v in sample],
    }