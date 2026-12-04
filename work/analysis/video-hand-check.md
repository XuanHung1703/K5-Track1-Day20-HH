# Phiếu kiểm tay · 10 cặp người–video

Mẫu ngẫu nhiên cố định seed 20. Chỉ dùng dòng 17–30/11/2026, giờ Việt Nam.

Hùng cho biết đã kiểm tay. Phiếu hiện ghi `232s` ở dòng 1, các ô kết luận còn trống. Kết quả tính từ log ở bảng bên dưới là 276,8 / 276,8 giây cho dòng này. Hai con số cần đối chiếu trước khi kết luận số cặp khớp.

Với mỗi cặp, tra độ dài trong 03, đọc **tất cả** dòng tương ứng ở 04, ghi khoảng phát,
gộp phần trùng, chia số giây phủ cho độ dài. Kết luận Có nếu đạt ≥90%.
Ghi riêng nếu có `video_ended`; sự kiện đó không thay phép tính độ phủ.

| # | Mã học viên | Mã video | Giây phủ / độ dài | ≥90% (tay) | Có `video_ended`? | Lý do nếu lệch |
|---|---|---|---|---|---|---|
| 1 | `HVF8A342` | `d01-r1-v05` |232s | | | |
| 2 | `HVBC6542` | `d01-r1-v01` | | | | |
| 3 | `HVAB72D7` | `d04-r3-v06` | | | | |
| 4 | `HVC5D0F6` | `d01-r1-v01` | | | | |
| 5 | `HVC3A4A2` | `d01-r1-v01` | | | | |
| 6 | `HVEA447C` | `d01-r1-v02` | | | | |
| 7 | `HVF8A342` | `d01-r1-v03` | | | | |
| 8 | `HV233925` | `d11-r1-v01` | | | | |
| 9 | `HV2FBEA3` | `d13-r1-v06` | | | | |
| 10 | `HVA9758D` | `d09-r2-v05` | | | | |

Sau khi điền xong, chạy từ thư mục repo:

```bash
PYTHONPATH=work/analysis python3 -c 'from pathlib import Path; from pprint import pprint; from preclass import summarize; pprint(summarize(Path("data"))["manual_review"])'
```

So với kết quả máy và cập nhật Chặng 2: khớp ___/10. Không tính ô trống là không khớp.

## Kiểm tra bằng thuật toán thứ hai

Codex chạy `python work/analysis/audit_video_sample.py` trên cùng 10 cặp. Script đọc lại CSV gốc, dùng điểm bắt đầu và điểm kết thúc để cộng thời gian có ít nhất một đoạn phát, rồi so số giây và kết luận ≥90% với cách gộp đoạn trong dashboard. Hai cách khớp **10/10**. Cột kiểm tay của hai người vẫn chờ họ tự điền.

| # theo phiếu | Giây phủ / độ dài | Độ phủ | Đạt ≥90% | Có `video_ended` |
|---|---:|---:|---|---|
| 1 | 276,8 / 276,8 | 100,00% | Có | Có |
| 2 | 115,7 / 343,8 | 33,65% | Không | Không |
| 3 | 232,4 / 232,4 | 100,00% | Có | Có |
| 4 | 8,8 / 343,8 | 2,56% | Không | Không |
| 5 | 343,8 / 343,8 | 100,00% | Có | Có |
| 6 | 19,6 / 369,8 | 5,30% | Không | Không |
| 7 | 195,1 / 195,1 | 100,00% | Có | Có |
| 8 | 0 / 245,0 | 0,00% | Không | Không |
| 9 | 206,3 / 206,3 | 100,00% | Có | Có |
| 10 | 210,0 / 210,0 | 100,00% | Có | Có |
