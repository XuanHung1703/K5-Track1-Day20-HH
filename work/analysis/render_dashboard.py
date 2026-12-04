"""Render the aggregate-only dashboard and a separate blind-check worksheet."""
from collections import Counter
import json
from pathlib import Path
import os

from PIL import Image, ImageDraw, ImageFont

from chat_sample import read_csv
from preclass import summarize
from segments import calculate as calculate_segments

ROOT = Path(__file__).resolve().parents[2]
INK, MUTED, BLUE, TEAL, AMBER = '#17283d', '#42566d', '#2556a5', '#00796b', '#a3510b'

CHAT_LABELS = {
    'tu_hoi': 'Tự hỏi', 'bam_nut': 'Bấm nút', 'dap_ngan': 'Đáp ngắn',
    'coc_loc': 'Cộc lốc', 'ngoai_bai': 'Ngoài bài',
    'neu_y_rieng': 'Nêu ý riêng', 'hoi_sau': 'Hỏi sâu',
}


def render(summary: dict, output: Path):
    im = Image.new('RGB', (1440, 2230), '#eef3f9')
    d = ImageDraw.Draw(im)

    def text(x, y, label, size=24, color=INK, bold=False):
        font_name = 'DejaVuSans-Bold.ttf' if bold else 'DejaVuSans.ttf'
        try:
            font = ImageFont.truetype(font_name, size)
        except OSError:
            font = ImageFont.truetype(str(Path(os.environ.get('WINDIR', 'C:/Windows')) / 'Fonts' / ('arialbd.ttf' if bold else 'arial.ttf')), size)
        d.text((x, y), label, fill=color, font=font)

    def card(x, y, w, h):
        d.rounded_rectangle((x, y, x+w, y+h), 16, fill='white', outline='#d8e1eb')

    d.rectangle((0, 0, 1440, 154), fill='#142b49')
    text(48, 22, 'PRECLASS  /  PRODUCT METRICS', 20, '#a4cef4', True)
    text(48, 55, 'Người học chuẩn bị bài như thế nào?', 43, 'white', True)
    text(48, 114, '17–30/11/2026 · Giờ Việt Nam · Đã loại nhóm dev và labcoach-k3', 21, 'white')
    text(48, 177, 'A  /  Tổng quan', 29, bold=True)
    cards = [
        ('active', 'Người có hoạt động', 'Mẫu số: tài khoản sau lọc'),
        ('video', 'Phát ≥90% video', 'Mẫu số: cặp người–video có log'),
        ('chat', 'Có gửi tin cho AI', 'Mẫu số: người active; tính cả nút'),
        ('notebook', 'Có viết Sổ hiểu bài', 'Mẫu số: người active sau ra mắt'),
        ('activation', 'Có viết trong 7 ngày đầu', 'Mẫu số: người mới đủ 7 ngày log'),
        ('retention', 'Hoạt động ngày 7–13 (tạm tính)', 'Chốt 30/11; ngày cuối chưa đủ log'),
    ]
    for i, (key, title, base) in enumerate(cards):
        x, y = 48 + (i % 3)*454, 226 + (i // 3)*130
        n, den = summary['metrics'][key]
        pct = f'{n/den:.1%}'.replace('.', ',') if den else 'Không đủ mẫu'
        card(x, y, 436, 116)
        text(x+16, y+11, title, 21, bold=True)
        counts = f'{n:,}/{den:,}'.replace(',', '.')
        text(x+16, y+38, f'{pct}  ·  {counts}', 31, BLUE, True)
        text(x+16, y+80, base, 17, MUTED)

    text(48, 496, 'B  /  Theo tính năng', 29, bold=True)
    f = summary['features']
    card(48, 548, 656, 400)
    text(68, 567, 'VIDEO · Vị trí có phát', 24, bold=True)
    text(68, 605, 'Số cặp người–video có phát trong từng phần 10% độ dài.', 17, MUTED)
    x0, y0, w, h = 117, 868, 550, 200
    maximum = max(n for _, n in f['video_positions'])
    top = max(500, ((maximum + 499) // 500) * 500)
    for val in range(0, top + 1, 500):
        y = y0-h*val/top
        d.line((x0, y, x0+w, y), fill='#dce5ef')
        text(66, y-10, str(val), 14, MUTED)
    for p, n in f['video_positions']:
        x = x0+w*p/100
        if n:
            d.rectangle((x+5, y0-h*n/top, x+w/10-5, y0), fill=BLUE)
    for p in range(0, 101, 20):
        text(x0+w*p/100-12, 880, f'{p}%', 14, MUTED)
    text(68, 914, 'Không cộng đoạn trùng; tua qua không tính là đã phát.', 16, MUTED)

    card(731, 548, 661, 400)
    text(751, 567, 'TRỢ GIẢNG AI · Vị trí gửi tin', 24, bold=True)
    text(751, 605, 'Chấm lớn = nhiều tin hơn, gộp theo phút và ngày học.', 17, MUTED)
    x0, y0, w, h = 805, 868, 541, 201
    grid = f['chat_grid']
    top = max((m for _, m, _ in grid), default=1) or 1
    for dd in (1, 7, 14, 21, 28):
        y = y0-h*(dd-1)/27
        d.line((x0, y, x0+w, y), fill='#dce5ef')
        text(764, y-9, str(dd), 14, MUTED)
    for dd, minute, n in grid:
        x, y = x0+w*minute/top, y0-h*(dd-1)/27
        r = 2 + n**.5
        d.ellipse((x-r, y-r, x+r, y+r), fill=TEAL)
    step = max(1, (top+5)//6)
    for m in range(0, top+1, step):
        text(x0+w*m/top-8, 883, str(m), 14, MUTED)
    text(751, 914, f'{f["chat_missing"]} tin thiếu vị trí hoặc ngày học, không vẽ. Trục ngang: phút.', 16, MUTED)

    card(48, 972, 1344, 443)
    text(68, 990, 'SỔ HIỂU BÀI · Từ ngày ra mắt', 24, bold=True)
    text(68, 1029, 'Số người khác nhau mỗi ngày. Viết lại: có nhận xét lần ≥2 cho một ý.', 18, MUTED)
    for i, (label, color) in enumerate((('Mở sổ', BLUE), ('Có bài viết mới', TEAL), ('Nhận xét lại bài viết', AMBER))):
        x = 70 + i*260
        d.rounded_rectangle((x, 1072, x+17, 1089), 4, fill=color)
        text(x+25, 1068, label, 17, MUTED)
    rows = f['notebook_by_day']
    x0, y0, w, h = 137, 1328, 1207, 199
    for n in range(0, 51, 10):
        y = y0-h*n/50
        d.line((x0-10, y, x0+w, y), fill='#dce5ef')
        text(84, y-10, str(n), 15, MUTED)
    for i, (day, *values) in enumerate(rows):
        x = x0 + i*w/len(rows)
        for j, (n, color) in enumerate(zip(values, (BLUE, TEAL, AMBER))):
            if n:
                d.rectangle((x+17*j, y0-n*h/50, x+17*j+12, y0), fill=color)
        text(x+6, y0+11, day[-2:], 15, MUTED)
    text(67, 1378, 'Ngày trong tháng 11 · Số theo ngày không cộng thành số người khác nhau cả kỳ.', 16, MUTED)
    text(48, 1441, 'Các thẻ đo hành vi quan sát được; không xác nhận người học hiểu bài hay AI tạo ra tác động.', 20, MUTED)
    card(48, 1480, 1344, 334)
    text(68, 1498, 'TRỢ GIẢNG AI · Phân bố nhãn A', 24, bold=True)
    label_counts = summary['chat_labels']
    total = sum(label_counts.values())
    text(68, 1535, f'{total} tin lấy mẫu từ toàn bộ bản xuất sau lọc · Nhãn AI thử nghiệm', 17, MUTED)
    for i, (key, label) in enumerate(CHAT_LABELS.items()):
        y = 1571 + 29*i
        n = label_counts.get(key, 0)
        text(68, y, label, 17, MUTED)
        if n:
            d.rounded_rectangle((220, y+3, 220+900*n/max(label_counts.values()), y+19), 4, fill=TEAL)
        value = f'{n}/{total} ({n/total:.1%})'.replace('.', ',') if total else '—'
        text(1140, y, value, 17, INK)
    text(68, 1781, 'Mẫu nhãn dùng kỳ khác với các thẻ A/B/C. Nhãn chưa được đối chiếu với người.', 16, MUTED)
    text(48, 1840, 'C  /  Nhóm hành vi trong kỳ', 29, bold=True)
    card(48, 1884, 1344, 310)
    text(68, 1903, 'Nhóm theo ngày hoạt động, tin không khớp mẫu nút và bài viết sổ', 21, bold=True)
    text(68, 1937, 'Nhóm chủ động tiềm năng không đồng nghĩa học sâu; số là quan sát, không phải tác động.', 17, MUTED)
    text(68, 1980, 'Nhóm', 20, bold=True)
    text(460, 1980, 'Số người', 20, bold=True)
    text(655, 1980, 'Có video ≥90%', 20, bold=True)
    text(930, 1980, 'Có tin khác mẫu nút', 20, bold=True)
    text(1210, 1980, 'Có viết sổ', 20, bold=True)
    for i, (name, row) in enumerate(summary['segments'].items()):
        y = 2025 + 45*i
        text(68, y, name, 20)
        for x, key in ((460, 'people'), (655, 'video_people'), (930, 'chat_people'), (1210, 'notebook_people')):
            text(x, y, str(row[key]), 20, BLUE, True)
    text(68, 2171, 'Mẫu: 314 người có hoạt động sau lọc; người ở đúng một nhóm.', 17, MUTED)
    im.save(output)


def export_dashboard(summary: dict, target: Path):
    target.mkdir(parents=True, exist_ok=True)
    aggregate = {key: summary[key] for key in ('period', 'accounts', 'rhythm', 'metrics', 'forks', 'features')}
    aggregate['segments'] = calculate_segments()
    aggregate['chat_labels'] = dict(Counter(row['nhan_A'] for row in read_csv(ROOT / 'work/3-labeling/labels.csv')))
    (target / 'aggregates.json').write_text(json.dumps(aggregate, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
    render(aggregate, target / 'dashboard.png')


def export_manual_sample(summary: dict, output: Path):
    lines = [
        '# Phiếu kiểm tay · 10 cặp người–video', '',
        'Mẫu ngẫu nhiên cố định seed 20. Chỉ dùng dòng 17–30/11/2026, giờ Việt Nam.', '',
        'Với mỗi cặp, tra độ dài trong 03, đọc **tất cả** dòng tương ứng ở 04, ghi khoảng phát,',
        'gộp phần trùng, chia số giây phủ cho độ dài. Kết luận Có nếu đạt ≥90%.',
        'Ghi riêng nếu có `video_ended`; sự kiện đó không thay phép tính độ phủ.', '',
        '| # | Mã học viên | Mã video | Giây phủ / độ dài | ≥90% (tay) | Có `video_ended`? | Lý do nếu lệch |',
        '|---|---|---|---|---|---|---|',
    ]
    for i, row in enumerate(summary['manual_review'], 1):
        lines.append(f'| {i} | `{row["learner"]}` | `{row["video"]}` | | | | |')
    lines += ['', 'Sau khi điền xong, chạy từ thư mục repo:', '', '```bash',
              "PYTHONPATH=work/analysis python3 -c 'from pathlib import Path; from pprint import pprint; from preclass import summarize; pprint(summarize(Path(\"data\"))[\"manual_review\"])'",
              '```', '', 'So với kết quả máy và cập nhật Chặng 2: khớp ___/10. Không tính ô trống là không khớp.', '']
    try:
        with output.open('x', encoding='utf-8') as stream:
            stream.write('\n'.join(lines))
    except FileExistsError:
        # A teammate may already have entered their manual results.
        return


if __name__ == '__main__':
    s = summarize(ROOT / 'data')
    export_dashboard(s, ROOT / 'work/dashboard')
    export_manual_sample(s, ROOT / 'work/analysis/video-hand-check.md')
