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

### Đọc hội thoại của bốn hồ sơ

Codex đã đọc và gắn nhãn A cho cả 44 tin trong kỳ. Bảng dưới dùng nhãn sau khi đọc nội dung, khác với kết quả mô hình thống kê ở trên. Từ giờ gửi tin và ngày học trong log, chỉ suy ra được thời điểm tương tác với trợ giảng. [CSV mã tin và nhãn](3-labeling/pro-profile-ai-review.csv).

| Hồ sơ | Ngày học có tin · giờ gửi (VN) | Tự hỏi | Đáp ngắn | Cộc lốc | Bấm nút | Hỏi sâu | Nêu ý riêng |
|---|---|---:|---:|---:|---:|---:|---:|
| P1 | Ngày 15 · 10h, 11h, 22h | 3 | 7 | 0 | 0 | 0 | 3 |
| P2 | Ngày 3, 5 · 12h | 1 | 2 | 0 | 0 | 4 | 1 |
| P3 | Ngày 1, 2, 9, 13 · 00h, 09h, 20h, 23h | 8 | 1 | 1 | 0 | 3 | 1 |
| P4 | Ngày 13 · 10h, 11h | 2 | 1 | 2 | 2 | 1 | 1 |

- **Hỏi tiếp cho thấy điểm chưa hiểu cụ thể.** P2 nhiều lần yêu cầu ví dụ về cách xử lý kết quả công cụ (T01725, T01728). P3 chuyển từ hỏi cấu trúc sang yêu cầu cách giải thích đơn giản hơn về eval harness (T01759, T01760). Nên cho người học chọn dạng giải thích khác sau khi nội dung ban đầu chưa rõ.
- **Nêu ý riêng có thể đi cùng nhầm lẫn.** P1 phân biệt điều kiện bắt buộc và việc còn tồn bằng cách nêu trách nhiệm và hạn xử lý (T01901). P4 thử giải thích sự khác nhau giữa chạy lại và làm lại bằng tỷ lệ cụ thể (T01766), nhưng nguyên nhân phải chạy lại chưa chính xác theo lời giải sau đó (T01769). Câu trả lời nên chỉ ra cụ thể phần đúng và phần hiểu sai.

Nhóm chủ động tiềm năng có **24/31** người phủ ≥90% ít nhất một video, so với **76/283** ở hai nhóm còn lại. Khác biệt này là mô tả hành vi. Chỉ bốn hồ sơ được đọc sâu, nên chưa ước lượng được tỷ lệ hỏi sâu của cả nhóm chủ động hay số đông.

### Đánh giá nội dung 20 phản hồi

Codex đọc năm phản hồi đầu theo thời gian của mỗi hồ sơ. Mức **Đạt** nghĩa là trả lời trực tiếp và đủ rõ theo ngữ cảnh có trong log. **Một phần** nghĩa là thiếu phần người học hỏi, giả định quá mức hoặc lặp lại cách giải thích khi người học cần cách khác. Mốc giờ và đáp án riêng của lớp vẫn cần đối chiếu tài liệu bài giảng.

| Hồ sơ · mã tin | Mức đáp ứng | Nhận xét về độ rõ và từ chối |
|---|---|---|
| P1 · T01889 | Đạt | Giải thích lựa chọn pilot và lý do chưa thể đưa vào production. Chưa đối chiếu đáp án B với đề gốc. |
| P1 · T01890 | Đạt | Nêu việc cần làm sau khi khóa code. Nên nói rõ phạm vi của quy tắc ngay từ đầu. |
| P1 · T01891 | Đạt | Xác nhận cách xử lý lỗi sau khóa code và chỉ rõ nơi ghi nhận lỗi. |
| P1 · T01892 | Đạt | Giải thích các phần nào được ghép và chúng thay thế gì trong khung chung. |
| P1 · T01893 | Một phần | Nêu rằng thiếu 2% sẽ trượt, nhưng không chỉ cách đo 98% hay tìm phần còn thiếu. |
| P2 · T01652 | Một phần | Câu hỏi gợi mở đúng tình huống, nhưng chưa làm rõ vai trò của công cụ, agent và giao diện khi báo sai trạng thái. |
| P2 · T01653 | Đạt | Phân biệt yêu cầu sản phẩm với đặc tả đánh giá, có ví dụ minh họa. |
| P2 · T01725 | Một phần | Giải thích điểm cần lọc, nhưng giả định người học vừa chọn A và chưa đưa ví dụ mới như họ yêu cầu. |
| P2 · T01726 | Một phần | Nhắc lại lý do lọc kết quả công cụ, chưa đổi cách giải thích sau tín hiệu chưa hiểu. |
| P2 · T01727 | Một phần | Nêu cơ chế nhưng vẫn chủ yếu lặp lại lời giải trước và tiếp tục hỏi ngược. |
| P3 · T01749 | Đạt | Ví dụ tra cứu phù hợp. Nên phân biệt mốc dữ liệu với thời điểm kết thúc huấn luyện và ngày phát hành. |
| P3 · T01750 | Đạt | Giải thích rõ hai bước mở rộng rồi thu hẹp qua hai giai đoạn. |
| P3 · T01752 | Đạt | Phân biệt quá trình eval với chỉ số do phép đánh giá tạo ra. |
| P3 · T01753 | Đạt | Trả lời trực tiếp vai trò gợi ý của LLM và việc con người cần rà, đặt tên. |
| P3 · T01754 | Đạt | Giữ câu trả lời nhất quán khi người học lặp lại cùng câu hỏi. |
| P4 · T01765 | Không đủ ngữ cảnh | Trợ giảng giới hạn phạm vi. Nội dung người học đã bị che nên không thể xác định có từ chối nhầm. |
| P4 · T01766 | Một phần | Hỏi ngược về điểm dễ nhầm, chưa chỉ ra trực tiếp cách phân biệt chạy lại với làm lại. |
| P4 · T01767 | Đạt | Nêu rõ chi phí và mẫu số. Phép chia 61,2/700 phù hợp với kết quả xấp xỉ 0,087. |
| P4 · T01768 | Chưa đạt | Chuyển sang câu hỏi chi phí ticket và yêu cầu hỏi lại, dù lượt trước tạo ngữ cảnh về chạy lại. |
| P4 · T01769 | Đạt | Khi người học lặp lại, phân biệt lỗi lúc chạy với kết quả sai cần làm lại. |

Trong 20 phản hồi có **12 đạt, 6 một phần, 1 chưa đạt và 1 không đủ ngữ cảnh**. T01765 có giới hạn phạm vi và T01768 có né câu hỏi mà bộ dò từ khóa trước đó bỏ sót. Đây là đánh giá của Codex trên bốn hồ sơ, chưa có lượt chấm độc lập của hai thành viên.

### Trả lời sếp — dự thảo từ số liệu

**Chưa đủ chứng cứ** để khẳng định Preclass giúp hiểu bài hay AI tạo ra cải thiện, vì log chưa có phép đo hiểu bài trước–sau độc lập; nên tiếp tục thử nghiệm AI có kiểm chứng thay vì kết luận hiệu quả.

| Con số | Định nghĩa và mẫu số |
|---|---|
| 816/1.967 = 41,5% | Cặp người–video trong kỳ đạt ít nhất 90% độ phủ đoạn phát trên tổng cặp có độ dài; phát không đồng nghĩa hiểu. |
| 102/314 = 32,5% | Người gửi ít nhất một tin AI trên người hoạt động; gồm cả tin bấm nút. |
| 25/314 = 8,0% | Người có ít nhất một ý viết sổ trên người hoạt động từ ngày ra mắt sổ. |

**Đề xuất:** thử một câu kiểm tra chuyển giao ngắn trước và sau lượt học hoặc hỏi AI, so sánh theo nhóm phù hợp; theo dõi việc sử dụng và độ đúng, không suy nguyên nhân chỉ từ tương quan.

**Tracking còn thiếu:** ghi thời điểm buổi lớp và kết quả bài kiểm tra hiểu bài độc lập trước–sau để biết người học có hiểu trước buổi học hay không.

Phần phân tích Chặng 4 đã có 44 nhãn theo nội dung, 20 lượt chấm phản hồi và ví dụ theo mã tin. Hùng xác nhận đã đọc bốn hồ sơ và cho biết Hiếu cũng đã đọc các hồ sơ.
