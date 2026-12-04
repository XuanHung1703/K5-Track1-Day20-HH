from datetime import date
from pathlib import Path
import unittest

from preclass import activity_days, coverage, eligible_for_next_week, summarize
from chat_sample import read_csv, sample_ids
from segments import calculate
from render_dashboard import export_dashboard, export_manual_sample
import json
from tempfile import TemporaryDirectory


class DashboardTest(unittest.TestCase):
    def test_rerun_preserves_existing_human_worksheet(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / 'video-hand-check.md'
            path.write_text('Kết luận đã kiểm tay', encoding='utf-8')
            export_manual_sample({'manual_review': []}, path)
            self.assertEqual(path.read_text(encoding='utf-8'), 'Kết luận đã kiểm tay')

    def test_export_has_valid_png_and_does_not_publish_private_sample(self):
        summary = summarize(ROOT / 'data')
        with TemporaryDirectory() as folder:
            target = Path(folder)
            export_dashboard(summary, target)
            buf = (target / 'dashboard.png').read_bytes()
            self.assertTrue(buf.startswith(b'\x89PNG\r\n\x1a\n'))
            aggregate = (target / 'aggregates.json').read_text(encoding='utf-8')
            self.assertNotIn(summary['manual_review'][0]['learner'], aggregate)
            self.assertNotIn('manual_review', aggregate)
            self.assertEqual(json.loads(aggregate)['metrics']['video'], [816, 1967])

ROOT = Path(__file__).resolve().parents[2]


class MetricsTest(unittest.TestCase):
    def test_model_sample_has_exact_ids_and_valid_labels(self):
        labeled = read_csv(ROOT / 'work/3-labeling/labels.csv')
        self.assertEqual(len(labeled), 300)
        self.assertEqual({row['ma_tin'] for row in labeled}, set(sample_ids()))
        allowed_a = {'coc_loc', 'ngoai_bai', 'bam_nut', 'dap_ngan', 'tu_hoi', 'hoi_sau', 'neu_y_rieng'}
        allowed_b = {'hieu_khai_niem', 'vi_du_ung_dung', 'lam_bai', 'phan_hoi_thao_luan', 'dinh_huong_lop', 'tai_khoan_ky_thuat', 'thu_nghiem_tro_ly', 'khac'}
        self.assertTrue(all(row['nhan_A'] in allowed_a and row['nhan_B'] in allowed_b for row in labeled))
        from preclass import button_proxy
        source = {row['ma_tin']: row for row in read_csv(ROOT / 'data/05_tutor_chat.csv')}
        self.assertTrue(all(row['nhan_A'] == 'bam_nut' for row in labeled if button_proxy(source[row['ma_tin']])))

    def test_chat_sample_excludes_internal_and_is_reproducible(self):
        sample = sample_ids()
        self.assertEqual(sample, sample_ids())
        self.assertEqual(len(set(sample)), 300)
        roster = {r['ma_hv']: r['nhom_lop'] for r in read_csv(ROOT / 'data/01_learners.csv')}
        messages = {r['ma_tin']: r['ma_hv'] for r in read_csv(ROOT / 'data/05_tutor_chat.csv')}
        self.assertTrue(all(roster[messages[i]] not in {'dev', 'labcoach-k3'} for i in sample))

    def test_segments_cover_all_active_people(self):
        segments = calculate()
        self.assertEqual(sum(row['people'] for row in segments.values()), 314)
        self.assertEqual(sum(row['completed_videos'] for row in segments.values()), 816)
        self.assertEqual(sum(row['notebook_people'] for row in segments.values()), 25)

    def test_coverage_merges_overlap_and_clips(self):
        self.assertEqual(coverage([(0, 50), (20, 70), (95, 110)], 100), .75)

    def test_missing_duration_is_not_zero(self):
        self.assertIsNone(coverage([], None))

    def test_ended_without_segments_cannot_prove_playback(self):
        self.assertEqual(coverage([], 100), 0)

    def test_chat_user_counts_but_ai_impression_does_not(self):
        row = {'ma_hv': 'HVC', 'thoi_diem_vn': '2026-11-17 12:00:00'}
        self.assertEqual(activity_days({'05': [row], '06': [{**row, 'ma_hv': 'HVA'}]}),
                         {'HVC': {'2026-11-17'}})

    def test_complete_next_week_required(self):
        end = date(2026, 11, 30)
        self.assertTrue(eligible_for_next_week(date(2026, 11, 17), end))
        self.assertFalse(eligible_for_next_week(date(2026, 11, 18), end))

    def test_retention_reports_full_day_sensitivity(self):
        s = summarize(ROOT / 'data')
        self.assertEqual(s['metrics']['retention'], [3, 7])
        self.assertEqual(s['metrics']['retention_full_day'], [0, 0])

    def test_playback_at_positions_excludes_seeked_over_gaps(self):
        from preclass import reached_bins
        self.assertEqual(reached_bins([(0, 7), (92, 100)], 100), {0, 9})
        self.assertEqual(reached_bins([(0, 10), (0, 10)], 100), {0})
        self.assertEqual(reached_bins([], 100), set())

    def test_snapshot_is_reproducible_and_sample_is_unique(self):
        s = summarize(ROOT / 'data')
        self.assertEqual(s, summarize(ROOT / 'data'))
        self.assertEqual(s['accounts']['total'], 2115)
        self.assertEqual(len({(r['learner'], r['video']) for r in s['manual_review']}), 10)
        self.assertGreater(s['metrics']['active'][0], s['metrics']['sessions_only'][0])
        for n, d in s['metrics'].values():
            self.assertTrue(0 <= n <= d, (n, d))
