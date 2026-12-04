# Chặng 4 · Phân nhóm, pro user, trả lời sếp

## Phân tích sơ bộ có thể tái lập

Kỳ 17–30/11/2026, dùng cùng 314 người hoạt động và cùng luật lọc Chặng 2. Mỗi người thuộc đúng một nhóm theo thứ tự sau:

1. **Chủ động tiềm năng:** ít nhất 3 ngày hoạt động và có ít nhất 3 tin không khớp hai mẫu nút hoặc có ít nhất một ý viết trong sổ.
2. **Quay lại:** không thuộc nhóm trên và có ít nhất 2 ngày hoạt động.
3. **Một ngày:** các người hoạt động còn lại, chỉ có dấu vết trong một ngày.

| Nhóm | Người (% trong 314) | Người có ≥1 video đạt 90% / tổng video đạt 90% | Người có tin không khớp mẫu nút / số tin | Người viết sổ / số ý |
|---|---:|---:|---:|---:|
| Chủ động tiềm năng | 31 (9,9%) | 24 / 244 | 27 / 196 | 12 / 50 |
| Quay lại | 164 (52,2%) | 63 / 534 | 30 / 102 | 6 / 21 |
| Một ngày | 119 (37,9%) | 13 / 38 | 26 / 102 | 7 / 22 |

Số tin trả lời bạn học AI trong ba nhóm lần lượt là 13, 6 và 1. Luật nhận diện tin theo hai mẫu là proxy: tin không khớp không chắc tự gõ, và có thể vẫn là tin ngắn hay ngoài bài. Các trục số ngày, tin và sổ đã dùng để định nghĩa nhóm nên không được trình bày sự khác biệt trên các trục ấy như một phát hiện độc lập. 24/31, 63/164 và 13/119 người của từng nhóm có ít nhất một cặp người–video đạt 90%; đây là mô tả tương quan, không chứng minh nhóm hay AI gây ra kết quả. Cặp không có độ dài video không được xác nhận đạt ngưỡng. Tập pro tiềm năng đã loại `dev` và `labcoach-k3`; chưa có cờ UAT riêng nên chưa thể loại hết tài khoản thử nghiệm.

Tái lập bằng `python work/analysis/segments.py`. [Dashboard A/B/C](dashboard/dashboard.png) chỉ chứa số tổng hợp.

## Bốn hồ sơ từ log

Chọn từ nhóm chủ động tiềm năng có tên nhóm lớp, sau khi loại nhóm kỹ thuật và hỗ trợ. Ưu tiên số lượt trả lời bạn học AI, rồi số tin khác mẫu nút và số ngày có hoạt động. P1–P4 là mã dùng trong báo cáo. Có thể tái lập bằng `python work/analysis/segments.py --profiles`.

| Hồ sơ | Ngày hoạt động | Cặp video đạt ≥90% | Ý viết trong sổ | Tin gửi / trả lời bạn học AI | Tin khớp mẫu nút | Nhãn A đã có trong mẫu ngẫu nhiên |
|---|---:|---:|---:|---:|---:|---|
| P1 | 5 | 2 | 0 | 13 / 8 | 0 | 2/13 · T01890 `dap_ngan`, T01903 `tu_hoi` |
| P2 | 6 | 5 | 0 | 8 / 3 | 0 | 0/8 |
| P3 | 6 | 24 | 3 | 14 / 1 | 0 | 2/14 · T01749 `neu_y_rieng`, T01756 `tu_hoi` |
| P4 | 3 | 2 | 0 | 9 / 1 | 2 | 0/9 |

- **Hai kiểu sử dụng AI và sổ.** P1 trả lời bạn học AI 8 lần và không có ý viết trong sổ. P3 trả lời 1 lần và có 3 ý viết. Cả hai đều có ví dụ về câu tự hỏi trong mẫu, lần lượt T01903 và T01756. Mức độ sử dụng sổ và bàn luận không nhất thiết đi cùng nhau trong bốn hồ sơ này.
- **Một người có thể gửi các tin có độ sâu khác nhau.** Mẫu nhỏ bắt được cả đáp ngắn của P1 (T01890) và nêu lập luận của P3 (T01749). Cả hai người cũng có tin tự hỏi. Các nhãn do AI gắn vẫn cần được rà trước khi dùng để đánh giá độ sâu của từng người.

Hai người dùng còn lại không có tin trong mẫu nhãn. Tính chung, chỉ **4/44 tin** của bốn hồ sơ đã có nhãn A thử nghiệm. Chưa đủ dữ liệu đã đọc để kết luận về độ sâu, mục đích hỏi, hoặc chất lượng các câu trả lời.

### Trả lời sếp — dự thảo từ số liệu

**Chưa đủ chứng cứ** để khẳng định Preclass giúp hiểu bài hay AI tạo ra cải thiện, vì log chưa có phép đo hiểu bài trước–sau độc lập; nên tiếp tục thử nghiệm AI có kiểm chứng thay vì kết luận hiệu quả.

| Con số | Định nghĩa và mẫu số |
|---|---|
| 816/1.967 = 41,5% | Cặp người–video trong kỳ đạt ít nhất 90% độ phủ đoạn phát trên tổng cặp có độ dài; phát không đồng nghĩa hiểu. |
| 102/314 = 32,5% | Người gửi ít nhất một tin AI trên người hoạt động; gồm cả tin bấm nút. |
| 25/314 = 8,0% | Người có ít nhất một ý viết sổ trên người hoạt động từ ngày ra mắt sổ. |

**Đề xuất:** thử một câu kiểm tra chuyển giao ngắn trước và sau lượt học hoặc hỏi AI, so sánh theo nhóm phù hợp; theo dõi việc sử dụng và độ đúng, không suy nguyên nhân chỉ từ tương quan.

**Tracking còn thiếu:** ghi thời điểm buổi lớp và kết quả bài kiểm tra hiểu bài độc lập trước–sau để biết người học có hiểu trước buổi học hay không.

**Chưa hoàn thành Gate 4.** Còn thiếu nhãn trên toàn bộ hội thoại của bốn hồ sơ và chấm năm câu trả lời AI cho mỗi người. Hai nhận xét hiện dựa trên số liệu hành vi và phần tin đã có nhãn thử.
