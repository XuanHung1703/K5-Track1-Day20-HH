# Preclass Before Pair Discussion Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox syntax for tracking.

**Goal:** Đưa bài lab từ bản nháp Chặng 1 tới bàn giao phiếu nhãn tay Chặng 3, Bước 2.

**Architecture:** Python đọc CSV tại chỗ, áp một bộ luật cho các bảng tổng hợp và dashboard. Tách chỗ cần hai thành viên tự làm khỏi kết quả có thể tái lập bằng mã.

**Tech Stack:** Python 3, `csv`, `unittest`, Matplotlib (render PNG với Agg), Markdown.

**Spec:** `docs/superpowers/specs/2026-12-04-preclass-before-pair-discussion-design.md`.

## Global Constraints

- Không sửa `data/`, không xuất nguyên văn chat hoặc bản viết của người học, không tự nhận đã kiểm tay hay trải nghiệm thay hai thành viên, không điền nhãn tay/chốt, không triển khai Chặng 4 và không nộp lên LMS.
- Giờ Việt Nam, chốt đến hết 30/11/2026; cửa sổ chung 17–30/11 cho so sánh ba tính năng. Báo riêng các kỳ mở rộng nếu dùng, không trộn mẫu số.

## Review Focus

- Xem lại đoạn trùng không cộng thêm độ phủ; độ dài thiếu không coi là 0%.
- Đến cuối bằng tua không tự động được tính hoàn tất.
- Người chỉ nhắn vẫn thuộc nhóm active theo hợp các nguồn; lời AI chủ động xuất hiện không tự tạo active.
- Cohort retention thiếu thời gian theo dõi không bị tính là rớt.
- Kiểm tay còn trống không biến thành kết quả khớp; PNG và nguồn tổng hợp không chứa văn bản riêng tư.

### Task 1: Luật và số có thể chạy lại

**Files:** `work/analysis/preclass.py`, `work/analysis/test_preclass.py`.

**Interfaces:** `coverage(intervals, duration) -> float | None`; `eligible_for_next_week(start, end) -> bool` (hai đối số là `date`); `summarize(data_dir: Path) -> dict` xuất các nhóm `accounts`, `rhythm`, `metrics`, `forks`, `features`, `manual_review`. Với `manual_review`, mã người/video và kết quả máy chỉ dùng để đối chiếu sau; tách khỏi phiếu cung cấp cho người kiểm.

- [ ] Viết kiểm thử: `coverage([(0,50),(20,70),(95,110)],100) == .75`; thời lượng thiếu → `None`; chỉ có sự kiện ended và không phát → `0.0` nếu độ dài biết; tin chat là hoạt động nhưng một lời bạn học AI xuất hiện không phải; retention 17–30/11 đủ theo dõi, bắt đầu 18/11 thì không đủ. Chạy `python3 -m unittest discover -s work/analysis` và xác nhận lỗi thiếu phần triển khai.
- [ ] Kiểm kê nhóm tài khoản và dấu hiệu sử dụng chỉ tại máy; ghi danh sách loại và lý do, không suy đoán danh tính. So lọc nhóm có bằng chứng với giữ toàn bộ; tách nhóm không ghi tên để phân tích độ nhạy thay vì mặc định loại.
- [ ] Cài luật N2–N5: active theo hợp phiên/hành vi video/tin người học/hành vi sổ so với session-only cùng kỳ; ≥90% phủ đoạn hợp trên cặp người–video so với `video_ended` trên cùng mẫu; viết sổ từ 17/11 theo file 07 và mở sổ theo file 08 trên active cùng kỳ; quay lại ngày khác so với ≥2 phiên cùng kỳ. Retention tuần kế tiếp là một metric riêng, dùng cửa sổ ngày 7–13 kể từ ngày đầu quan sát và loại cohort thiếu ngày theo dõi. Soát timestamp thực tế từ CSV trước khi chốt mẫu số.
- [ ] Xuất số nhịp theo ngày/tuần, bảng metric, năm ngã rẽ, video retention theo độ phủ, phân bố chat theo ngày học/vị trí dạng bin, funnel sổ theo ngày và mẫu 10 cặp với seed cố định. Chat: báo có tính câu bấm nút; nếu so phương án loại, chỉ dùng hai mẫu dễ nhận diện từ từ điển và ghi là ước lượng, không dùng nhãn tay.
- [ ] Chạy lại unittest và phép tổng hợp hai lần, kiểm cùng seed cho cùng mẫu; kiểm tỷ lệ không vượt 100%, mẫu số không rỗng không bị chia 0, số đếm trước/sau lọc có thể đối chiếu.

### Task 2: Bài viết, dashboard, bàn giao

**Files:** `work/1-product.md`, `work/2-metrics-dashboard.md`, `work/dashboard/README.md`, `work/dashboard/dashboard.png`, `work/dashboard/aggregates.json`, `work/analysis/render_dashboard.py`, `work/analysis/video-hand-check.md`, `work/3-labeling/README.md`, `work/AI_SUPPORT_LOG.md`.

**Interfaces:** `render(summary: dict, output: Path) -> None` chỉ dùng các nhóm tổng hợp của Task 1, không dùng `manual_review`; PNG và JSON lấy từ cùng một lần chạy.

- [ ] Ghi 6–8 metric và cột nguồn, 6 thành phần retention, ba giả thuyết, lọc nhóm, hai phương án mỗi N1–N5, ba insight, cùng mục đối chiếu hai câu hỏi AI. Chỉ ghi nguyên văn phản hồi thực tế; nếu không có phiên đối chiếu đáp ứng điều kiện dữ liệu của lab, đánh dấu phần đó chưa xác minh thay vì bịa. North Star lý tưởng là hiểu bài có kiểm chứng; proxy phải ghi nhãn đúng, không khẳng định tác động nhân quả.
- [ ] Bổ sung nhịp dùng app từ dữ liệu và giữ nguyên phân biệt giữa ảnh minh họa sẵn có với trải nghiệm thật. Xuất phiếu kiểm 10 cặp, giữ cột kết luận của người kiểm và số khớp trống.
- [ ] Render PNG A/B: A tối đa 6 thẻ có tử/mẫu và thời gian; B có ba tính năng; ghi rõ C chưa thuộc phạm vi. Kiểm đọc ảnh, đối chiếu số trên thẻ với bảng, kiểm JSON không có mã người/mã tin hay nguyên văn. Giữ file nguồn ở dạng bảng đã tổng hợp.
- [ ] Viết bàn giao Chặng 3: mỗi người tự điền cột mình, sau đó tính số khớp trên 30, trao đổi từng điểm lệch rồi mới điền nhãn chốt; không có đáp án sinh bằng AI. Cập nhật nhật ký AI theo những thao tác thực tế.
- [ ] Chạy `git diff --check` và `git diff --exit-code -- data/ work/3-labeling/hand-labels.csv`; xác nhận phiếu nhãn giữ nguyên, không có dashboard C hay thay đổi trên LMS.
