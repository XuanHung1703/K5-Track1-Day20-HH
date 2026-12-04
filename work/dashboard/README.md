# Dashboard Preclass · Chặng 2

- [dashboard.png](dashboard.png): phần A (tổng quan) và B (ba tính năng); phần C thuộc Chặng 4.
- [aggregates.json](aggregates.json): bảng tổng hợp dùng để tái lập ảnh, không chứa mã tin, mã học viên hoặc văn bản người học.
- [Luật, mẫu số và phân tích](../2-metrics-dashboard.md).

Tạo lại từ thư mục gốc với Python 3, Pillow và font DejaVu Sans:

```bash
python3 work/analysis/render_dashboard.py
python3 -m unittest discover -s work/analysis -v
```

Nếu chưa có [phiếu kiểm tay](../analysis/video-hand-check.md), script sẽ tạo phiếu trống. Chạy lại không ghi đè phiếu đã có.
