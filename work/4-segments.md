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

### Phân loại cả 44 tin bằng mô hình chạy tại máy

Mô hình hồi quy logistic dùng đặc trưng ký tự TF-IDF, kênh, loại tin và lời AI được phản hồi nếu có. Hai mẫu câu nút đã biết luôn được gắn `bam_nut`. Dữ liệu huấn luyện lấy từ nhãn AI thử nghiệm Chặng 3. Loại toàn bộ tin thuộc bốn người được phân tích, rồi chia theo người học với seed 20. Tập huấn luyện có 225 tin và tập giữ lại có 69 tin. Sau phép so sánh, mô hình được huấn luyện lại trên toàn bộ 294 tin còn lại để dự đoán bốn hồ sơ.

| Cách dự đoán | Khớp nhãn AI trên 69 tin giữ lại | Macro-F1 |
|---|---:|---:|
| Luôn đoán nhãn phổ biến nhất (`tu_hoi`) | 32/69 (46,4%) | 0,091 |
| Mô hình tại máy và luật mẫu nút | 53/69 (76,8%) | 0,599 |

Độ khớp này dùng nhãn AI làm mốc tham chiếu. Tập giữ lại chỉ có hai tin `hoi_sau` và ba tin `neu_y_rieng`, nên kết quả của các nhãn hiếm còn thiếu chắc chắn.

| Hồ sơ | Tự hỏi | Đáp ngắn | Cộc lốc | Bấm nút | Hỏi sâu | Nêu ý riêng |
|---|---:|---:|---:|---:|---:|---:|
| P1 | 4 | 5 | 1 | 0 | 0 | 3 |
| P2 | 3 | 3 | 1 | 0 | 1 | 0 |
| P3 | 11 | 1 | 1 | 0 | 0 | 1 |
| P4 | 1 | 1 | 3 | 2 | 0 | 2 |

Không có dự đoán `ngoai_bai` trong bốn hồ sơ. Ví dụ về bất đồng: T01890 được lượt AI ban đầu gắn `dap_ngan` còn mô hình tại máy gắn `tu_hoi`. Do vậy dùng số đếm để tìm tin cần đọc kỹ, chưa dùng để kết luận ai học sâu.

### Kiểm tra sơ bộ 20 câu trả lời AI

Với mỗi hồ sơ, chọn năm tin đầu theo thời gian. **20/20** có nội dung phản hồi. Không có câu nào khớp các cụm từ từ chối đã tìm. Phép kiểm tra chuỗi có thể bỏ sót cách diễn đạt khác và chưa chấm nội dung theo các tiêu chí đúng, rõ, hoặc từ chối nhầm.

| Hồ sơ | Mã tin được kiểm tra |
|---|---|
| P1 | T01889, T01890, T01891, T01892, T01893 |
| P2 | T01652, T01653, T01725, T01726, T01727 |
| P3 | T01749, T01750, T01752, T01753, T01754 |
| P4 | T01765, T01766, T01767, T01768, T01769 |

Tái lập bằng `python work/analysis/profile_chat.py` với scikit-learn 1.9.1. Chương trình xuất mã tin, nhãn và số đếm.

### Đọc và nhận xét nội dung bốn phản hồi

Codex đọc bốn cặp tin–phản hồi đã có mã trong mẫu nhãn Chặng 3 của P1 và P3. Bảng đánh giá mức đáp ứng câu hỏi, độ rõ và dấu hiệu từ chối. Các mốc bài giảng hoặc tiêu chí riêng của lớp cần nguồn bài giảng để xác nhận. Mẫu chọn theo dữ liệu đã có, chỉ đại diện cho bốn trường hợp này.

| Hồ sơ · mã tin | Đáp ứng câu hỏi | Độ rõ và điểm cần sửa | Từ chối |
|---|---|---|---|
| P1 · T01890 | Phản hồi trực tiếp việc xử lý lỗi sau khi khóa code. | Nêu rõ cách ghi lỗi vào danh sách rủi ro. Nên nói ngay rằng quy tắc áp dụng sau thời điểm khóa trong bài tập cụ thể. Mốc giờ chưa được đối chiếu. | Không |
| P1 · T01903 | Giải thích ASR và lý do vượt ngưỡng thì không qua cổng đánh giá. | Công thức dễ đọc. Nên định nghĩa lượt tấn công thành công theo rubric của bộ kiểm thử, vì một lượt có thể bị tính là thành công trong kiểm thử dù chưa gây hậu quả thực tế. Ngưỡng cụ thể không xuất hiện trong câu trả lời. | Không |
| P3 · T01749 | Giải thích giới hạn kiến thức của mô hình và nêu cách bổ sung dữ liệu mới. | Ví dụ tra cứu làm rõ cách khắc phục. Nên phân biệt mốc dữ liệu, thời điểm kết thúc huấn luyện và ngày phát hành. Ba thời điểm có thể khác nhau. | Không |
| P3 · T01756 | Đưa ra số trace khởi đầu và dấu hiệu dừng khi các nhóm lỗi đã ổn định. | Có điều kiện dừng dễ áp dụng. Các mốc đếm nên được ghi là kinh nghiệm gợi ý, phụ thuộc độ đa dạng của tập trace. | Không |

Cả **4/4** phản hồi đều đề cập trực tiếp chủ đề người học đưa ra và **0/4** có lời từ chối. Hai mã T01890 và T01749 cũng được kiểm tra tự động ở bảng trên. Phép đọc này bổ sung kiểm tra độ rõ và độ phù hợp, nhưng chưa phủ năm phản hồi cho mỗi hồ sơ.

### Trả lời sếp — dự thảo từ số liệu

**Chưa đủ chứng cứ** để khẳng định Preclass giúp hiểu bài hay AI tạo ra cải thiện, vì log chưa có phép đo hiểu bài trước–sau độc lập; nên tiếp tục thử nghiệm AI có kiểm chứng thay vì kết luận hiệu quả.

| Con số | Định nghĩa và mẫu số |
|---|---|
| 816/1.967 = 41,5% | Cặp người–video trong kỳ đạt ít nhất 90% độ phủ đoạn phát trên tổng cặp có độ dài; phát không đồng nghĩa hiểu. |
| 102/314 = 32,5% | Người gửi ít nhất một tin AI trên người hoạt động; gồm cả tin bấm nút. |
| 25/314 = 8,0% | Người có ít nhất một ý viết sổ trên người hoạt động từ ngày ra mắt sổ. |

**Đề xuất:** thử một câu kiểm tra chuyển giao ngắn trước và sau lượt học hoặc hỏi AI, so sánh theo nhóm phù hợp; theo dõi việc sử dụng và độ đúng, không suy nguyên nhân chỉ từ tương quan.

**Tracking còn thiếu:** ghi thời điểm buổi lớp và kết quả bài kiểm tra hiểu bài độc lập trước–sau để biết người học có hiểu trước buổi học hay không.

**Chưa hoàn thành Gate 4.** Đã có nhãn dự đoán cho toàn bộ tin của bốn hồ sơ, kiểm tra sơ bộ 20 phản hồi và đọc kỹ bốn phản hồi thuộc hai hồ sơ. Còn thiếu phần đọc sâu toàn bộ hội thoại và chấm đủ năm phản hồi cho mỗi hồ sơ.
