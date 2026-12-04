# Dashboard Preclass · Chặng 2

- [dashboard.png](dashboard.png): tổng quan, ba tính năng, phân bố nhãn AI thử nghiệm và nhóm hành vi.
- [aggregates.json](aggregates.json): bảng tổng hợp dùng để tái lập ảnh, không chứa mã tin, mã học viên hoặc văn bản người học.
- [Luật, mẫu số và phân tích](../2-metrics-dashboard.md).

Tạo lại từ thư mục gốc với Python 3, Pillow và font DejaVu Sans hoặc Arial trên Windows:

```bash
python3 work/analysis/render_dashboard.py
python3 -m unittest discover -s work/analysis -v
```

Nếu chưa có [phiếu kiểm tay](../analysis/video-hand-check.md), script sẽ tạo phiếu trống. Chạy lại không ghi đè phiếu đã có.
