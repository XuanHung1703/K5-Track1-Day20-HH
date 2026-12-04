# Chặng 1 · Hiểu sản phẩm

## Lượt dùng app 

**Bài:** Ngày 11 — *Một ticket, ba chân*.

1. **Xem video và làm câu hỏi giữa bài.** Người học xem hơn 3 phút, đến câu hỏi giữa bài thì chọn một đáp án và đọc phản hồi trước khi xem tiếp.
2. **Hỏi Snoop.** Câu hỏi : “Nếu yêu cầu hoàn tiền nằm trong hạn mức, agent có được tự hoàn tiền luôn không?” Phản hồi : “Chưa chắc. Hạn mức quyết định yêu cầu có bị chặn ngay hay không. Nếu quy trình yêu cầu người duyệt, agent vẫn phải chờ duyệt trước khi thực hiện.”
3. **Trao đổi với bạn học AI và thử hỏi từ slide.** Khi Naveen hỏi liệu agent có nên gửi thông báo đến địa chỉ ghi trong ticket không, người học trả lời rằng nên lấy người nhận từ nguồn đã được xác thực. Sau đó, người học bôi đen phần nói về người duyệt và bấm **Hỏi tutor** để thấy câu hỏi được điền sẵn trước khi gửi.
4. **Viết Sổ hiểu bài và nhờ nhận xét.** Người học tự tóm tắt: “Đạt điều kiện để đi tiếp không đồng nghĩa đã được phép thực hiện.” Sau khi đọc nhận xét  yêu cầu một ví dụ cụ thể, người học bổ sung trường hợp yêu cầu hoàn tiền hợp lệ nhưng vẫn cần người duyệt.

**Nhận xét :** Ví dụ hoàn tiền giúp phân biệt hai việc dễ nhầm: kiểm tra một yêu cầu có hợp lệ và quyết định ai có quyền phê duyệt. Điểm dễ hiểu sai khi đọc log là câu hỏi tự điền từ slide có thể trông giống câu người học tự viết. Tương tự, log có thể ghi nhận lượt nhờ Snoop nhận xét Sổ, nhưng riêng sự kiện đó chưa chứng minh người học đã nắm được bài.

Phần này đối chiếu các thao tác trên Preclass với từ điển dữ liệu. Hùng xác nhận đã tự dùng thử Preclass. Ảnh và các quan sát chi tiết bên dưới được ghi trong lượt kiểm tra riêng do Codex thực hiện trên tài khoản Hùng.

## Bản đồ dấu vết

| Thao tác | File và sự kiện | Cột quan trọng | Có thể và không thể kết luận |
|---|---|---|---|
| Vào lớp | `02_app_sessions.csv`, `view_opened` | `ma_hv`, `thoi_diem_vn`, `man_hinh` | Ghi nhận mở màn, không xác nhận hiểu bài. |
| Mở video | `04_video_events.csv`, `video_opened` | `ma_hv`, `video`, `mo_tu_giay` | Ghi vị trí mở, không chứng minh đã xem. |
| Phát, dừng, chuyển tab | `04_video_events.csv`, `video_segments_flushed` | `cac_doan_da_xem`, `ly_do_ghi`, `toc_do_phat` | Đo đoạn phát; không chắc đang chú ý. Gộp đoạn trùng để tính độ phủ. |
| Tua video | `04_video_events.csv`, `video_seeked` | `tua_tu_giay`, `tua_den_giay`, `tua_qua_cau_hoi` | Ghi nhận tua; không biết lý do hay người học có hiểu đoạn bỏ qua. |
| Hỏi trợ giảng | `05_tutor_chat.csv` | `ma_tin`, `kenh`, `kieu`, `cau_hoc_vien_viet`, `cau_ai_tra_loi` | Có tin và phản hồi; không mặc định tin do nút tạo là tự hỏi, không khẳng định trả lời giúp hiểu. |
| Bạn học AI lên tiếng | `06_ai_classmate_messages.csv` | `agent`, `loi_ai_ma`, `vi_tri_trong_video_giay` | Biết lời xuất hiện, không chứng minh học viên đọc hoặc phản hồi. |
| Trả lời bạn học AI | `05_tutor_chat.csv` nối với `06_ai_classmate_messages.csv` | `kenh`, `kieu`, `dang_tra_loi_loi_ai_ma`, `loi_ai_ma` | Ghi nhận tin trả lời trong khung trao đổi. Lượt AI tự lên tiếng trong file 06 chỉ cho thấy lời đó xuất hiện. |
| Bôi đen chữ rồi bấm Hỏi tutor | `05_tutor_chat.csv` nếu câu được gửi | `cau_hoc_vien_viet`, `kenh`, `kieu` | Mẫu câu tự điền là dấu hiệu để tách tin bấm nút. Một bản nháp chưa gửi không tạo tin trong file 05. |
| Gửi đáp án checkpoint giữa video | Bản xuất không có cột đáp án hoặc kết quả checkpoint | `04.tua_qua_cau_hoi`, `05.dang_lam_bai` là dấu vết gián tiếp | Preclass có hiển thị đúng/sai. Log tua và trạng thái lúc hỏi AI không đủ để tính tỷ lệ trả lời đúng. |
| Viết sổ và nhờ nhận xét | `07_notebook_entries.csv`, `08_notebook_events.csv` | `y_chinh`, `che_do`, `so_lan_nho_nhan_xet`, `su_kien` | Có dấu vết viết và nhận xét; không chắc hiểu đúng và ghi nhớ lâu. |

## Lượt dùng thử trên Preclass

Ngày 04/12/2026, Codex phát bài Ngày 1 đến **03:45**. Trong khung trao đổi, Codex trả lời Naveen về sự khác biệt giữa phân loại email rác và tạo ảnh. Naveen tiếp tục hỏi cách phân loại một hệ thống có thể làm cả hai việc, rồi Snoop tham gia trao đổi.

Codex hỏi Snoop cách LLM dự đoán token tiếp theo và vì sao câu trả lời có thể sai. Snoop giải thích việc chấm xác suất, chọn token, thêm vào ngữ cảnh và lặp lại. Phản hồi làm rõ vì sao văn bản trôi chảy vẫn có thể sai và đưa các mốc xem lại bài giảng. Câu trả lời sẽ chính xác hơn nếu nói rõ rằng một ứng dụng có thể cấp công cụ tra cứu cho mô hình.

Trong Sổ hiểu bài, Codex viết một ý phân biệt AI, machine learning và LLM. Snoop đánh dấu “Hiểu tốt” rồi gợi ý phân biệt LLM với chatbot và AI tạo sinh. Giao diện cũng nói nhận xét này không tính vào điểm hay mức nắm vững. Vì vậy, bài phân tích dùng lượt viết và lượt nhận xét để đo hành vi sử dụng sổ.

![Câu hỏi và phản hồi Snoop trong lượt dùng thử của Codex](img/snoop-hung.jpg)

### Lượt dùng thử Ngày 11 trên Microsoft Edge

Codex dùng tài khoản Hùng để thử bài **Một ticket, ba chân**. Video dừng ở câu hỏi giữa bài lúc **03:34**. Codex chọn **B** và Preclass báo **Chính xác**.

Ví dụ hoàn tiền của Snoop làm rõ chỗ dễ nhầm giữa quy tắc tự động và bước người duyệt. Yêu cầu vượt giới hạn bị chặn ngay, còn yêu cầu trong giới hạn vẫn có thể phải chờ người duyệt. Snoop cũng đưa ba mốc để xem lại phần giải thích. Khi bôi đen một đoạn slide rồi bấm **Hỏi tutor**, ô chat tự điền câu xin giải thích đoạn đó. Một câu hỏi đầy đủ trong log vì thế vẫn có thể bắt đầu từ nút gợi ý. Trong luồng chat với Naveen, Codex giải thích vì sao địa chỉ ghi trong ticket không nên quyết định người nhận của hệ thống.

Trong Sổ hiểu bài, nhận xét đầu tiên là **Cần củng cố**. Bản viết đã phân biệt được lỗi của chatbot và agent, nhưng còn thiếu ví dụ về hậu quả khó hoàn tác. Codex bổ sung ví dụ này và giải thích việc cấp thêm quyền có thể làm thiệt hại lan rộng. Khi gửi lại, Snoop báo **Hiểu tốt**. Điểm hữu ích của lượt thử là Snoop chỉ rõ chỗ cần sửa, để người dùng biết nên bổ sung gì. Mức nhận xét này vẫn cần một phép chấm độc lập nếu dùng để đo mức hiểu bài của học viên.
![Ảnh hỏi đáp Snoop đã lưu trong repo](img/snoop-hieu.png)
### Nhận xét từ lượt kiểm tra trên app

Sau khi trực tiếp sử dụng Preclass, tôi nhận thấy Snoop là một tính năng hữu ích trong quá trình tự học, đặc biệt khi cần làm rõ những nội dung chưa hiểu trong bài giảng. Thay vì chỉ cung cấp một câu trả lời ngắn, Snoop có thể đưa ra ví dụ cụ thể và giải thích các tình huống liên quan, giúp tôi hiểu rõ hơn sự khác biệt giữa việc một yêu cầu đáp ứng điều kiện xử lý và việc agent thực sự có quyền thực hiện yêu cầu đó.

Tôi cũng đánh giá cao khả năng tương tác với nội dung bài học, chẳng hạn như bôi đen một đoạn slide và sử dụng chức năng Hỏi tutor để đặt câu hỏi về chính phần nội dung đang đọc. Điều này giúp việc hỏi đáp có ngữ cảnh hơn, thay vì phải tự diễn đạt lại toàn bộ nội dung cần hỏi.

Tuy nhiên, tôi nhận thấy phản hồi của AI chưa thể được xem là bằng chứng chắc chắn rằng người học đã hiểu bài. Người học vẫn cần tự diễn đạt lại kiến thức hoặc áp dụng vào một tình huống tương tự để kiểm tra mức độ hiểu của mình. Tương tự, phản hồi nhận xét Sổ hiểu bài có thể giúp xác định những điểm còn thiếu, nhưng cần có tiêu chí đánh giá độc lập để xác nhận mức độ tiến bộ.

Nhìn chung, trải nghiệm sử dụng cho thấy Preclass không chỉ hỗ trợ tiếp nhận nội dung mà còn tạo điều kiện để người học chủ động đặt câu hỏi, trao đổi và tự kiểm tra cách hiểu của mình. Đây là giá trị tôi đánh giá cao nhất ở sản phẩm.

### Minh chứng từ lượt tự trải nghiệm của hai thành viên

| Thành viên | Đã ghi nhận | Cần bổ sung |
|---|---|---|
| Hùng | Hùng xác nhận đã tự dùng thử Preclass. | Chưa xác định được ảnh và nhận xét riêng gắn với lượt tự làm. |
| Hiếu | Repo có ảnh đặt tên theo Hiếu. | Chưa xác định được ảnh và nhận xét riêng gắn với lượt tự làm của Hiếu. |

Hai tệp `snoop-hung.jpg` và `snoop-hieu.png` hiển thị cùng một màn hình hỏi đáp. Chúng không chứng minh được hai lượt trải nghiệm khác nhau. Ảnh minh họa câu hỏi về cách mô hình dự đoán từ tiếp theo, khác câu hỏi hoàn tiền ở phần mô tả lượt dùng app.

Theo [hướng dẫn Chặng 1](../docs/1-understand-product.md#dùng-thử), mỗi bạn xem ít nhất 3 phút, làm câu hỏi giữa video nếu có, hỏi Snoop, trả lời một bạn học AI, thử bôi đen và bấm **Hỏi tutor** nếu bài có slide, rồi viết một ý trong Sổ và nhờ Snoop nhận xét. Khi ghi nhận xét, chỉ cần nêu chỗ cụ thể mà câu trả lời giúp hiểu rõ hơn hoặc vẫn chưa giải đáp được.

## Core Action Card

Core job: chuẩn bị để hiểu nội dung trước buổi học và nhận ra điểm chưa rõ.

| Phạm vi | Core action | Core value event đề xuất | Lý do |
|---|---|---|---|
| Cả sản phẩm | Người học chuẩn bị một chủ đề trước buổi lớp; xong khi giải thích được một ý trọng tâm bằng lời mình và chỉ ra điều còn vướng. | Giải thích đúng một ý trước buổi lớp, chấm theo rubric. | Mở ứng dụng không xác nhận đã hiểu. |
| Video | Người học xem đoạn liên quan tới một ý trọng tâm; xong khi kiểm tra được ý đó bằng một câu tự giải thích hoặc câu hỏi nội dung. | Trả lời đúng câu hỏi kiểm tra ý vừa xem. | Video tới cuối có thể do tua hoặc để chạy. |
| Trợ giảng | Người học nêu một điểm chưa rõ, đối chiếu phản hồi với bài giảng; xong khi giải thích hoặc áp dụng được ý mà không chép lại câu AI. | Giải thích đúng hoặc giải được câu tương tự sau lượt hỏi. | AI trả lời không chứng minh câu đúng hoặc người học đã hiểu. |
| Sổ hiểu bài | Người học viết lại một ý bằng lời mình, sửa khi cần; xong khi ý chính đúng và có thể nêu một ví dụ phù hợp. | Bản viết đạt tiêu chí chính xác và diễn đạt độc lập. | Mở sổ hoặc viết chữ chưa đủ chứng minh hiểu. |

Những value event này là mục tiêu đề xuất; dữ liệu hiện có chỉ cung cấp dấu hiệu gián tiếp.

## Nhịp sử dụng

Giả thuyết: đo theo buổi học hoặc tuần có thể phù hợp hơn mặc định đo hằng ngày. Dữ liệu không có lịch lớp nên chưa thể xác nhận.

Sau khi loại `dev` và `labcoach-k3`, `02_app_sessions.csv` ghi **652** sự kiện `session_started` trong kỳ 17–30/11: **272** phiên trong 17–23/11 và **380** phiên trong 24–30/11. Gộp hai tuần theo thứ (mỗi thứ xuất hiện hai lần): thứ Sáu **143**, thứ Ba **121**, so với thứ Năm **55** và Chủ nhật **56**. Hai giờ có số phiên cao nhất là **09:00–09:59 (62)** và **14:00–14:59 (52)**, giờ Việt Nam. Đây là số phiên, không phải số người; có thể chịu ảnh hưởng lịch buổi học hoặc kỳ phát hành. Dùng nhịp **tuần** cho retention để không đòi người học quay lại hằng ngày, nhưng chưa thể kết luận nhịp bám lịch lớp vì không có lịch lớp trong bản xuất. [Luật lọc và nguồn số](2-metrics-dashboard.md).
