# Chặng 2 · Đo và dựng dashboard

**Kỳ chính: 17–30/11/2026 (giờ Việt Nam)**, từ ngày Sổ hiểu bài ra mắt tới ngày xuất dữ liệu. Mỗi tỷ lệ dưới đây có tử và mẫu cùng kỳ và cùng nhóm, trừ các đối chiếu có ghi rõ luật khác. Ngày đầu quan sát dùng toàn bộ lịch sử có trong bản xuất, không phải ngày tạo tài khoản. Ngày 30/11 là ngày chốt bản xuất; các file có sự kiện cuối vào những giờ khác nhau, nên không coi ngày này là một ngày theo dõi đủ 24 giờ.

## Bộ metric

| # | Metric | Luật và nguồn | Kết quả | Loại / lý do |
|---|---|---|---|---|
| 1 | Có hoạt động trong kỳ | Người khác nhau có `session_started` hoặc `view_opened` ở 02, dấu vết phát/mở/tua/kết thúc ở 04, tin ở 05, ý trong 07 hoặc thao tác trong 08 (trừ lời nhắc ôn chỉ hiện ra); nối `ma_hv`, lấy ngày sự kiện, riêng 07 dùng `tao_luc_vn`. | 314/2.089 (15,0%) | Output: quy mô sử dụng trên danh sách sau lọc. |
| 2 | Activation: có bản viết trong 7 ngày đầu | Mốc đầu: ngày đầu quan sát thấy hoạt động theo #1. Activation: có ý tự viết không trống (`07.che_do= viet`, `hoc_vien_viet`), vào ngày 0–6. Chỉ tính người mới quan sát từ 17/11 nếu ngày thứ 7 không muộn hơn ngày chốt bản xuất. | 1/21 (4,8%) | Proxy giá trị: người học thử diễn đạt bằng lời mình; không phải thước đo activation qua video/AI. |
| 3 | Retention tuần 1 | Từ mốc đầu như #2, có ít nhất một ngày hoạt động vào ngày 7–13. Chỉ tính cohort mới đủ thời gian theo dõi. | 3/7 (42,9%) | Output về quay lại, mẫu nhỏ; không khái quát cho toàn bộ người học. |
| 4 | Cặp người–video có độ phủ phát ≥90% | Một cặp `ma_hv × video` có dấu vết ở 04 và có `03.do_dai_giay`. Lấy hợp các đoạn `04.cac_doan_da_xem`, chặn trong độ dài video. Cặp không ghi đoạn phát có độ phủ quan sát 0. | 816/1.967 (41,5%) | Output về độ sâu; phát không đồng nghĩa chú ý. |
| 5 | Có gửi tin cho trợ giảng hoặc bạn học AI | `05.ma_hv` có ≥1 tin trong kỳ, gồm hỏi, trả lời, @ và mẫu câu do nút sinh; mẫu là người active #1. Không lấy lượt lời AI tự hiện ở 06. | 102/314 (32,5%) | Output về độ rộng tính năng. |
| 6 | Có viết Sổ hiểu bài | `07.ma_hv` có ≥1 dòng `che_do=viet` với `hoc_vien_viet` không trống, tạo trong kỳ; mẫu là người active từ ngày ra mắt. | 25/314 (8,0%) | Proxy cho diễn đạt lại, không đảm bảo đúng hoặc bền vững. |
| 7 | Tỷ lệ lượt tua vượt câu hỏi giữa video | `04.su_kien=video_seeked`, tử số `tua_qua_cau_hoi=1`, mẫu số mọi lượt tua. | 0/2.530 trong kỳ | Output / guardrail: kiểm khả năng bỏ qua kiểm tra khi đẩy độ phủ; 0 trong log không chứng minh không bỏ qua. |
| 8 | Có ít nhất một ý được nhận xét lại | `08.su_kien=so_hieu_bai_reviewed`, `che_do=viet`, `lan_nho_nhan_xet≥2`, đếm người, mẫu là active trong kỳ. | 13/314 (4,1%) | Proxy cho quay lại bản viết; nhờ nhận xét lại không đảm bảo đã sửa hoặc hiểu hơn. |

**Activation:** ngày đầu có dấu vết → viết một ý vào sổ → trong 7 ngày tính từ ngày đầu (gồm ngày đó). Dùng để đo adoption sớm của Sổ, không đại diện cho mọi cách nhận giá trị từ Preclass.

**Retention đủ sáu thành phần:** (1) tài khoản sau lọc, lần đầu quan sát từ 17/11; (2) ngày đầu có dấu vết theo #1; (3) có ít nhất một ngày có dấu vết theo #1; (4) nhịp tuần, kiểm theo từng ngày lịch Việt Nam; (5) kỳ đầu sau tuần bắt đầu, ngày 7–13; (6) mẫu số 7 người có ngày thứ 14 không muộn hơn ngày chốt (chỉ cohort 17/11); ngày cuối chỉ quan sát đến thời điểm bản xuất. Kết quả **tạm tính 3/7**: bốn người chưa thấy quay lại có thể thiếu theo dõi cuối ngày 30/11. Nếu chỉ tính đến 29/11, không còn cohort nào đủ điều kiện; không báo tỷ lệ cho phương án đó. Không suy rộng; do giới hạn lịch sử có thể nhầm người từng dùng trước khi bắt đầu tracking thành người mới.

**North Star đề xuất:** tỷ lệ người học giải thích đúng ít nhất một ý trọng tâm trước giờ học, chấm theo rubric chung và/hoặc một câu chuyển giao kiến thức. **Chưa có số outcome trực tiếp**: 07 chỉ có văn bản/nhận xét AI, không có điểm rubric độc lập, phép đo trước–sau hay lịch lớp. Thẻ viết Sổ là **proxy**, không thay North Star. **Chỉ báo sớm:** có viết ít nhất một ý trong 7 ngày đầu. **Canh chừng:** tỷ lệ tua vượt câu hỏi; thêm tracking trả lời đúng hoặc bỏ qua câu hỏi giữa video để biết việc tua có bỏ mất đoạn kiểm tra không.

## Ba giả thuyết

1. Trong những người có cặp video quan sát được, người gửi tin AI thường có ít nhất một video đạt 90% độ phủ hơn, vì họ dùng nhiều công cụ để học cùng bài. Đây là giả thuyết về tương quan, không phải tác động AI.
2. Nhiều người mở sổ nhưng chưa viết, có thể vì thao tác mở chỉ thể hiện tò mò còn bước viết đòi hỏi thời gian và nỗ lực.
3. Ngữ cảnh AI tập trung ở vài vị trí bài giảng; có thể do chỗ khó, nhưng cũng có thể vì nhiều người xem cùng bài hoặc có mẫu câu/nút tại đó.

## Lọc tài khoản

- `01.nhom_lop`: loại **5 `dev`** (nhóm phát triển có hoạt động trong log) và **21 `labcoach-k3`** (nhóm hỗ trợ theo tên nhóm). Không có cờ UAT riêng: không khẳng định đã nhận diện được mọi tài khoản thử nghiệm phân vào lớp thật. Không loại người chỉ vì họ dùng nhiều.
- Giữ **53 `(không ghi)`** vì thiếu tên nhóm chưa phải bằng chứng nội bộ; **3** active trong kỳ. Nếu bỏ thêm nhóm này, active giảm **314 → 311**, roster **2.089 → 2.036** (15,0% → 15,3%).
- Bản xuất đầy đủ: **1.429/2.115** tài khoản không có dòng ở bất kỳ log 02/04/05/06/07/08 nào. Sau lọc: **1.406/2.089**. Không có dấu vết không đồng nghĩa chưa học ở nơi khác.
- Trong kỳ chung, lọc làm roster **2.115 → 2.089**, active **315 → 314**, tin AI **584 → 582**, và người gửi **103 → 102**.

## Năm ngã rẽ

| # | Chọn | Kết quả | Cách khác | Kết quả | Vì sao |
|---|---|---:|---|---:|---|
| N1 · Lọc | Loại `dev` và `labcoach-k3`, tính adoption AI trên active | 102/314 = 32,5% | Giữ toàn bộ, tính cùng luật | 103/315 = 32,7% | Tách hoạt động của người học khỏi kỹ thuật/hỗ trợ. |
| N2 · Active | Hợp dấu vết người học từ 02/04/05/07/08, 17–30/11 | 314/2.089 = 15,0% | Chỉ `session_started`, cùng kỳ | 228/2.089 = 10,9% | Không bỏ người chỉ có log từ một tính năng. Dùng kỳ chung, không ghép mẫu số của cả học kỳ. |
| N3 · Xem hết | ≥90% độ phủ hợp đoạn trên mỗi cặp người–video | 816/1.967 = 41,5% | Có `video_ended`, cùng tập cặp | 788/1.967 = 40,1% | Tới cuối có thể do tua; 22 cặp có ended nhưng không đạt 90%. 1.965 cặp có `video_opened`; 2 cặp còn lại có log khác nên vẫn tính (không giả định log mở luôn đầy đủ). |
| N4 · Dùng sổ | Có viết một ý từ ngày ra mắt, mẫu là active cùng kỳ | 25/314 = 8,0% | Có mở tab sổ, cùng mẫu | 115/314 = 36,6% | Tách hành động tạo giá trị tiềm năng khỏi lượt ghé; không chia cho người chưa có cơ hội dùng sổ. |
| N5 · Quay lại | Có dấu vết trên ≥2 ngày lịch, mẫu là active kỳ | 195/314 = 62,1% | Có ≥2 `session_started`, cùng mẫu | 128/314 = 40,8% | Hai phiên có thể cùng ngày; ngược lại một người có log học nhiều ngày mà không có nhiều session. Đây là repeat usage, không phải cohort retention #3. |

## Kiểm tay 10 cặp người × video

[Phiếu kiểm tra](analysis/video-hand-check.md) lấy mẫu seed 20 và đã được điền lại từ log. Giá trị 232 giây trước đó do Hùng nhập tùy ý đã được thay bằng kết quả tính lại 276,8 / 276,8 giây. Hùng xác nhận Hùng và Hiếu đều đã kiểm tay; bảng kết quả riêng của từng thành viên chưa được ghi lại.

Phép kiểm tra bổ sung bằng thuật toán thứ hai khớp **10/10 cặp** với dashboard về độ phủ và kết luận ≥90%. Trong mẫu 10 cặp, **6 đạt** ngưỡng và **4 không đạt**. Số khớp này so sánh hai phép tính từ log. Chi tiết và lệnh tái lập nằm ở cuối phiếu.

## Đối chiếu với AI

Dưới đây là nguyên văn hai câu trả lời do trợ lý OpenCode tạo trong lần làm bài này, dùng kết quả tính **tại máy** trên cùng bản xuất, không gửi CSV nguyên văn tới một dịch vụ đối chiếu khác. Đây là đối chiếu về cách diễn đạt và mẫu số, **không phải lần kiểm toán độc lập**. Nếu nhóm cần so với một phiên AI độc lập theo yêu cầu của lab, chỉ thực hiện khi đã xác nhận chế độ không dùng dữ liệu để huấn luyện và giữ bí mật văn bản người học.

**“Bao nhiêu % người học xem hết video?”**

> Trong kỳ 17–30/11, 100 trên 311 người có log video và thời lượng video xác định đã có ít nhất một video phát đủ 90%, tức 32,2%. Nếu câu hỏi là có bao nhiêu lượt người–video phát đủ 90%, kết quả là 816 trên 1.967 cặp, tức 41,5%.

**Đối chiếu:** hai tỷ lệ cùng đúng theo hai đơn vị. 32,2% đúng với câu hỏi về người; 41,5% phù hợp với thẻ về độ phủ từng video. Người xem nhiều bài đóng góp nhiều cặp nhưng chỉ được đếm một lần trong 32,2%.

**“Bao nhiêu % người học dùng trợ giảng AI?”**

> Trong 314 người hoạt động sau lọc, 102 người đã gửi ít nhất một tin tới trợ giảng hoặc bạn học AI, tức 32,5%, gồm cả tin có mẫu do nút tạo. Nếu bỏ hai mẫu câu nút dễ nhận diện, còn 83 người có ít nhất một tin không khớp hai mẫu đó, tức 26,4%. Đây không phải số người chắc chắn tự gõ.

**Đối chiếu:** dashboard dùng 32,5% vì đo người **gửi tin**. Có 182/582 tin khớp hai mẫu nút; 26,4% là cách kiểm độ nhạy cho tự hỏi, không dùng thay nhãn tay vì câu giống mẫu có thể được tự gõ/gõ lại và câu khác mẫu không chứng minh mức chủ động.

**Lượt rà AI bổ sung:** Dựa trên các số đã có trong báo cáo, câu hỏi về người và câu hỏi về cặp người–video có mẫu số khác nhau. Vì vậy, 100/311 = 32,2% trả lời tỷ lệ người có ít nhất một video đạt ngưỡng, còn 816/1.967 = 41,5% mô tả các cặp người–video đạt ngưỡng. Với trợ giảng AI, 102/314 = 32,5% đếm người đã gửi ít nhất một tin, kể cả tin theo mẫu nút. Các tỷ lệ này cùng kỳ và bộ lọc theo định nghĩa đã ghi. Lượt rà này do Codex thực hiện sau khi thấy số trong báo cáo, nên không phải tính toán độc lập từ dữ liệu gốc.

## Dashboard

[Ảnh PNG phần A/B/C](dashboard/dashboard.png) · [bảng nguồn tổng hợp](dashboard/aggregates.json). Phần C là phân nhóm hành vi sơ bộ, xem [Chặng 4](4-segments.md).

Phần B có thêm phân bố nhãn A trên 300 tin lấy mẫu từ toàn bộ bản xuất sau lọc. Mẫu này khác kỳ 17–30/11 của thẻ gửi tin. Thẻ vẫn đo mọi người có gửi tin trong kỳ, bao gồm câu từ nút và tin ngắn. Giả thuyết về điểm khó theo vị trí vẫn cần mẫu số lượt xem ở mỗi vị trí. [Chi tiết nhãn AI](3-labeling/agreement.md).

**Gate 2 chưa đóng:** kết quả kiểm tay chưa được ghi đủ để đối chiếu, chưa có lượt đối chiếu AI độc lập theo yêu cầu của lab, và chưa có outcome hiểu bài được xác minh. Không lấy proxy viết Sổ thay cho outcome.

| Thẻ A | Kết quả | Mẫu số và cách đọc | So với |
|---|---:|---|---|
| Người có hoạt động | 314/2.089 | Tài khoản sau lọc, định nghĩa #1 | 228/2.089 nếu chỉ lấy phiên. |
| Phát ≥90% video | 816/1.967 | Cặp người–video sau lọc có log và biết độ dài | 788/1.967 nếu dùng ended. |
| Có gửi tin AI | 102/314 | Người active; tính cả hai mẫu nút | 83/314 khi loại mẫu nút. |
| Có viết Sổ | 25/314 | Người active từ ngày ra mắt | 115/314 nếu chỉ mở tab. |
| Viết trong 7 ngày đầu | 1/21 | Người lần đầu quan sát đủ 7 ngày | Không có chuẩn lịch sử tương đương trước khi sổ ra mắt. |
| Hoạt động ngày 7–13 | 3/7 | Người lần đầu quan sát đủ 14 ngày | Không suy rộng từ một cohort nhỏ. |

Thẻ là output hoặc proxy như trong bảng metric, không có thẻ outcome đã xác minh. Phần B hiển thị số cặp có phát ở từng dải 10% độ dài video (mỗi cặp tính một lần mỗi dải; tua qua không tính; ít cặp phát ở dải sau không chứng minh họ dừng tại dải trước), mật độ chat có vị trí, và chuỗi mở/viết/nhận xét lại sổ theo ngày. Có **98/582** tin thiếu ngày học hoặc vị trí, không đưa vào biểu đồ chat.

## Ba insight

| Điều thấy | Giải thích có thể | Kiểm tiếp |
|---|---|---|
| **63/102 = 61,8%** người gửi AI và có cặp video đạt ít nhất một video 90%, so với **37/209 = 17,7%** ở người có cặp video nhưng không gửi AI. | Phù hợp giả thuyết 1 về tương quan; người vốn chăm hơn có thể dùng cả AI lẫn video nhiều hơn. | So trong cùng ngày học/cohort và theo mức hoạt động trước đó; muốn nói tác động cần so kết quả học tập với nhóm đối chứng. |
| **25/115 = 21,7%** người mở Sổ cũng có bản viết trong kỳ. Riêng 27/11 có **45** người mở, **8** người viết (hai tập theo ngày, không suy ra funnel từng người). | Ủng hộ việc tách mở và viết; chưa biết lý do chênh. | Xem log soạn nháp/bỏ dở và thử một gợi ý viết ngắn; đo số bài hợp rubric, không đồng nhất mở nhiều với hiểu nhiều. |
| Trong **484** tin có vị trí/ngày học dùng được, ô đông nhất là **33 tin** ở phút 0 của ngày học 1. | Có cụm vị trí (giả thuyết 3), chưa đủ nói đó là chỗ khó vì chưa chia cho số người xem và chưa tách câu nút tại điểm đó. | Ghép theo ngày học, thêm mẫu số lượt phát tại vị trí và kiểm loại tin sau bước gắn nhãn. |
