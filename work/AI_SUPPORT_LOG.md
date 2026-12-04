# AI Support Log

| Chặng | Dùng AI để làm gì (công cụ, model) | AI sai, hời hợt hoặc bỏ sót ở đâu | Chúng tôi tự sửa hay tự quyết lại điều gì |
|---|---|---|---|
| 1 | OpenCode (`9router/combo`): rà bản nháp và tính lại nhịp sau lọc theo kỳ chung. Trải nghiệm trợ lý làm trước đó được mô tả trong Chặng 1. | Thăm dò cũ là lượt phiên thô; không đủ suy ra nhịp lớp hay việc cả hai người đã dùng app. | Đã tách bằng chứng log khỏi trải nghiệm cá nhân. Hai thành viên cần tự xác nhận nhận xét app; giữ nhịp tuần như lựa chọn đo, không khẳng định lịch lớp. |
| 2 | OpenCode (`9router/combo`): đọc schema, viết luật, chạy số tại máy, tạo dashboard, đưa hai câu trả lời đối chiếu và chọn mẫu kiểm tay. | “Xem hết” dễ nhập nhằng số người/cặp và `ended`/độ phủ; loại mẫu nút không chứng minh tự gõ. Không có outcome hiểu bài đã chấm độc lập. | Bài phân tích báo cả hai cách và mẫu số; thẻ viết Sổ được ghi là proxy. Chờ hai bạn kiểm tay 10 cặp và xác nhận lựa chọn; không điền kết quả thay. |
| 3 | Codex (GPT-6): gắn nhãn thử 300 tin ngẫu nhiên và 30 tin phiếu, đề xuất bộ B. | Lượt mẫu đầu thiếu tin trước; chỉ bổ sung ngữ cảnh 11 trường hợp nghi hỏi tiếp và sửa 6 nhãn. `khac` vượt ngưỡng. Chưa có nhãn chốt nên chưa đo chính xác, bảng nhầm lẫn hay lỗi thật. | Hai người phải tự gắn nhãn độc lập rồi bàn và chốt; không điền cột nhãn người bằng nhãn AI. Rà bộ B và sửa prompt, kiểm trên tập giữ lại. |
| 4 | Codex: viết và chạy mã phân nhóm theo hành vi, thêm phần C vào dashboard, viết dự thảo trả lời sếp. | Nhóm chủ động theo số ngày, tin và viết sổ không chứng minh học sâu; mẫu nút không xác định chắc tin tự gõ; chưa đọc sâu 4 pro user. | Cần hai thành viên kiểm tra luật nhóm và làm những phần đọc, đánh giá còn thiếu; không báo đã hoàn thành Gate 4. |

Lượt bổ sung của Codex kiểm tra độ phủ trên 10 cặp bằng một thuật toán khác, thêm biểu đồ phân bố nhãn A và trích bốn hồ sơ từ số đếm hành vi. Phép tính khớp 10/10 cặp. Chỉ 4 trong 44 tin của bốn hồ sơ có nhãn A từ lượt chạy thử. Các kết quả đó được báo riêng để hai thành viên có thể rà lại.

Codex sau đó chạy mô hình tại máy để dự đoán nhãn A cho đủ 44 tin, tách tập đo theo người học và loại bốn người cần dự đoán khỏi dữ liệu huấn luyện. Việc so với nhãn AI cho biết mức khớp với lượt chạy thử. Kiểm tra 20 câu trả lời chỉ xác nhận có phản hồi và dò mẫu từ chối, chưa chấm nội dung.

Codex đọc và nhận xét thêm bốn phản hồi thuộc hai hồ sơ P1 và P3. Nhận xét chỉ xét độ phù hợp và độ rõ dựa trên nội dung đã có. Các mốc và tiêu chí riêng của bài giảng chưa được xác nhận.

Sau khi được phép đọc thêm dữ liệu đã ẩn danh, Codex đọc đủ 44 tin, gắn nhãn A theo nội dung và đánh giá năm phản hồi đầu của mỗi hồ sơ. Kiểm tra từ khóa ban đầu bỏ sót T01765 và T01768. Bản phân tích mới nêu cụ thể trường hợp thiếu ngữ cảnh và trường hợp chuyển sang câu hỏi khác.

Codex dùng Microsoft Edge để kiểm tra bài Ngày 11 trên Preclass. Giao diện chấm một checkpoint, soạn câu hỏi từ phần chữ được bôi đen và nhận xét hai phiên bản của một ý viết trong sổ. Chặng 1 ghi rõ Codex thực hiện và phân biệt phản hồi trên giao diện với các trường có trong bản xuất lab.

Cập nhật 4/12: Antigravity gắn nhãn 30 tin, theo ghi nhận trong bài là được coach cho phép dùng AI. Đây không phải hai lượt gắn nhãn độc lập của hai thành viên. Tại thời điểm này chưa chạy prompt v2 và chưa có lượt kiểm tay 10 cặp video. Lượt kiểm tra Preclass trên Edge được ghi ở trên.

Cập nhật tiếp theo: Codex bổ sung prompt v2 và rà 15 tin cuối. Lượt rà diễn ra sau khi đã thấy nhãn cũ, vì vậy kết quả chỉ là so sánh thăm dò với nhãn AI, không phải đánh giá mù hay nhãn người.

Codex kiểm tra lại hai ảnh minh họa và phát hiện chúng hiển thị cùng một màn hình; liên kết ảnh bị sai phần mở rộng đã được sửa. Codex rà cách diễn giải mẫu số của hai chỉ số video và AI dựa trên các số đã có, và chạy 13 phép thử mã thành công. Lượt rà mẫu số không phải kiểm toán độc lập từ dữ liệu gốc.

Hùng xác nhận đã đọc bốn hồ sơ và cho biết Hiếu cũng đã đọc. Hùng cho biết giá trị 232 giây từng điền là nhập tùy ý. Phiếu đã được điền lại bằng kết quả tính từ log. Sau đó Hùng xác nhận Hùng và Hiếu đều đã kiểm tay 10 cặp; bảng kết quả riêng của từng thành viên chưa được ghi lại.

Rà bổ sung 53 tin từng được gắn `khac` trong mẫu 300. Một số tin thiếu ngữ cảnh có thể liên quan đến học tập; chưa đổi nhãn hay báo tỷ lệ mới. Bổ sung ví dụ và quy tắc đề xuất cho lần chạy sau, giữ nguyên prompt và kết quả của các lượt trước.

Sau đó bổ sung nhãn B `thu_nghiem_tro_ly` và rà lại T00478, T00751. Tỷ lệ `khac` của mẫu thiết kế 50 tin giảm từ 12% xuống 8%; toàn mẫu 300 tin giảm từ 17,7% xuống 17% vì mới sửa hai tin. Kết quả model ban đầu được giữ riêng trong `model-sample-v1.csv`.

Hùng xác nhận đã đọc và đồng ý với 30 nhãn cột người 1. Theo Hùng, Hiếu cũng đã đọc và đồng ý với nhãn ở cột người 2. Hai cột được AI điền trước lượt rà này; xem chi tiết và giới hạn trong `3-labeling/agreement.md`.
