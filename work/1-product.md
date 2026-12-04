# Chặng 1 · Phân tích nháp

Bản nháp: hai thành viên cần tự trải nghiệm và bổ sung ảnh thật.

## Bản đồ dấu vết

| Thao tác | File và sự kiện | Cột quan trọng | Có thể và không thể kết luận |
|---|---|---|---|
| Vào lớp | `02_app_sessions.csv`, `view_opened` | `ma_hv`, `thoi_diem_vn`, `man_hinh` | Ghi nhận mở màn, không xác nhận hiểu bài. |
| Mở video | `04_video_events.csv`, `video_opened` | `ma_hv`, `video`, `mo_tu_giay` | Ghi vị trí mở, không chứng minh đã xem. |
| Phát, dừng, chuyển tab | `04_video_events.csv`, `video_segments_flushed` | `cac_doan_da_xem`, `ly_do_ghi`, `toc_do_phat` | Đo đoạn phát; không chắc đang chú ý. Gộp đoạn trùng để tính độ phủ. |
| Tua video | `04_video_events.csv`, `video_seeked` | `tua_tu_giay`, `tua_den_giay`, `tua_qua_cau_hoi` | Ghi nhận tua; không biết lý do hay người học có hiểu đoạn bỏ qua. |
| Hỏi trợ giảng | `05_tutor_chat.csv` | `ma_tin`, `kenh`, `kieu`, `cau_hoc_vien_viet`, `cau_ai_tra_loi` | Có tin và phản hồi; không mặc định tin do nút tạo là tự hỏi, không khẳng định trả lời giúp hiểu. |
| Bạn học AI lên tiếng | `06_ai_classmate_messages.csv` | `agent`, `loi_ai_ma`, `vi_tri_trong_video_giay` | Biết lời xuất hiện, không chứng minh học viên đọc hoặc phản hồi. |
| Viết sổ và nhờ nhận xét | `07_notebook_entries.csv`, `08_notebook_events.csv` | `y_chinh`, `che_do`, `so_lan_nho_nhan_xet`, `su_kien` | Có dấu vết viết và nhận xét; không chắc hiểu đúng và ghi nhớ lâu. |

## Trải nghiệm thử

Trợ lý đã dùng tài khoản đang mở để hỏi Snoop về dự đoán token và khả năng trả lời sai. Snoop giải thích sinh token theo xác suất và dẫn tới các đoạn bài giảng. Câu trả lời giúp nắm ý chính; nhận định không tra kho sự thật cần được hiểu theo ngữ cảnh mô hình đơn thuần vì một hệ thống có thể bổ sung truy xuất ngoài.

Trợ lý cũng thử viết về AI, machine learning và LLM trong Sổ hiểu bài. Snoop trả “Hiểu tốt” và gợi ý phân biệt LLM với chatbot và toàn bộ AI tạo sinh. Đây là thao tác của trợ lý, không phải bằng chứng Hùng hoặc Hiếu đã tự trải nghiệm.

### Trải nghiệm trên tài khoản của Hùng do trợ lý thực hiện

- Ngày 04/12/2026, trợ lý phát bài Ngày 1 đến mốc 03:45; đồng hồ phát hiển thị tiến độ, không chứng minh Hùng đã tự xem hoặc nghe.
- Trợ lý trả lời bạn học AI Naveen: phân loại email rác và tạo ảnh là hai tác vụ khác nhau. Naveen tiếp tục hỏi về một hệ có thể làm nhiều tác vụ; sau đó Snoop phản hồi trong cuộc trao đổi.
- Câu hỏi Snoop về cách LLM dự đoán token và phản hồi của Snoop được ghi lại trong ảnh dưới đây. Đánh giá của trợ lý: phản hồi giúp nắm ý dự đoán token và nguy cơ sai; phần nói mô hình không tra sự thật chỉ nên áp dụng cho mô hình thuần, vì một hệ thống có thể bổ sung truy xuất.

![Câu hỏi và phản hồi Snoop trên tài khoản của Hùng](img/snoop-hung.jpg)

**Còn thiếu:** Hùng tự xem lại và ghi nhận xét của mình; Hiếu tự trải nghiệm, bổ sung ảnh và nhận xét riêng. Cả hai cần xác nhận các phần chung.

## Core Action Card

Core job: chuẩn bị để hiểu nội dung trước buổi học và nhận ra điểm chưa rõ.

| Phạm vi | Core action | Core value event đề xuất | Lý do |
|---|---|---|---|
| Cả sản phẩm | Người học chuẩn bị nội dung, giải thích lại ý chính và làm rõ điểm chưa hiểu. | Giải thích đúng một ý sau khi học, cần đánh giá bổ sung. | Mở ứng dụng không xác nhận đã hiểu. |
| Video | Xem phần liên quan và kiểm tra ý chính. | Giải thích hoặc trả lời đúng về nội dung đã xem. | Video tới cuối có thể do tua hoặc để chạy. |
| Trợ giảng | Hỏi để làm rõ điểm chưa hiểu và kiểm tra câu trả lời. | Giải thích hoặc áp dụng được ý sau trao đổi. | AI trả lời không chứng minh câu đúng hoặc người học đã hiểu. |
| Sổ hiểu bài | Viết lại một ý bằng lời mình, sửa khi cần. | Bản viết đúng theo tiêu chí rõ ràng. | Mở sổ hoặc viết chữ chưa đủ chứng minh hiểu. |

Những value event này là mục tiêu đề xuất; dữ liệu hiện có chỉ cung cấp dấu hiệu gián tiếp.

## Nhịp sử dụng

Giả thuyết: đo theo buổi học hoặc tuần có thể phù hợp hơn mặc định đo hằng ngày. Dữ liệu không có lịch lớp nên chưa thể xác nhận.

Thăm dò `02_app_sessions.csv`: có 1.939 dòng `session_started`, trong đó 380 dòng vào 09:00–09:59 và 198 dòng vào 14:00–14:59, giờ Việt Nam. Đây là số phiên thô chưa lọc test/UAT/nội bộ, không phải số người; chưa chứng minh nhịp theo buổi hoặc tuần. Hiếu cần bổ sung phân tích theo ngày sau khi thống nhất luật lọc.
