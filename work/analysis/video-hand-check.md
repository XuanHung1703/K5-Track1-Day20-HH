# Phiếu kiểm tay · 10 cặp người–video

Mẫu ngẫu nhiên cố định seed 20. Chỉ dùng dòng 17–30/11/2026, giờ Việt Nam.

Với mỗi cặp, tra độ dài trong 03, đọc **tất cả** dòng tương ứng ở 04, ghi khoảng phát,
gộp phần trùng, chia số giây phủ cho độ dài. Kết luận Có nếu đạt ≥90%.
Ghi riêng nếu có `video_ended`; sự kiện đó không thay phép tính độ phủ.

| # | Mã học viên | Mã video | Giây phủ / độ dài | ≥90% (tay) | Có `video_ended`? | Lý do nếu lệch |
|---|---|---|---|---|---|---|
| 1 | `HVF8A342` | `d01-r1-v05` | | | | |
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
