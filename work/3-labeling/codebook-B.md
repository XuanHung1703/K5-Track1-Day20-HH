# Bộ nhãn B · Người học cần gì khi nhắn AI

**Bản AI đề xuất, chưa đạt gate.** Chọn ngẫu nhiên bằng `random.Random(20)` trên toàn bộ log 05 sau loại `dev` và `labcoach-k3`; 50 tin đầu của mẫu 300 được đọc để phác thảo nhóm. Đây là nhãn AI, không phải nhãn tay của hai thành viên. Các ví dụ dưới đây là mã tin, không chép nội dung. Nhãn kỹ thuật không xuất hiện trong 50 tin đầu, hai ví dụ lấy từ phần còn lại của mẫu.

| Nhãn | Định nghĩa | Ví dụ 1 | Ví dụ 2 | Dễ nhầm và phân biệt |
|---|---|---|---|---|
| `hieu_khai_niem` | Cần giải thích một khái niệm hay nội dung bài. | T00471 | T01474 | Với `vi_du_ung_dung`: chọn ứng dụng khi trọng tâm là ví dụ hay tình huống sử dụng. |
| `vi_du_ung_dung` | Cần ví dụ, so sánh hoặc cách áp dụng vào tình huống. | T00152 | T00642 | Với `hieu_khai_niem`: xem mục đích chính là làm rõ định nghĩa hay dùng trong tình huống. |
| `lam_bai` | Cần hỗ trợ giải hoặc hiểu lỗi trong một câu hỏi hay bài tập. | T01822 | T01031 | Với `hieu_khai_niem`: chọn `lam_bai` khi gắn trực tiếp với câu hay nhiệm vụ đang làm. |
| `phan_hoi_thao_luan` | Trả lời hoặc tiếp tục thảo luận câu hỏi của bạn học AI. | T01440 | T00911 | Với `hieu_khai_niem`: nếu người học đang trả lời câu của bạn AI, ưu tiên loại này. |
| `dinh_huong_lop` | Cần biết nội dung, cấu trúc, tài nguyên hoặc tổ chức lớp học. | T01197 | T00825 | Với `hieu_khai_niem`: ưu tiên định hướng nếu hỏi tổng quan hoặc vị trí tài nguyên. |
| `tai_khoan_ky_thuat` | Cần hỗ trợ thao tác, quyền truy cập, lỗi kỹ thuật hoặc quyền riêng tư của app. | T01335 | T00541 | Với `dinh_huong_lop`: lỗi và cách sử dụng hệ thống thuộc kỹ thuật. |
| `khac` | Tin không rõ nhu cầu học hoặc không nhằm học tập. | T00751 | T00349 | Với `dinh_huong_lop`: chỉ chọn khác khi không thể xác định một nhu cầu học hay vận hành. |

Một tin chỉ chọn một nhu cầu chính theo thứ tự ưu tiên ở cột phân biệt; quy tắc còn cần con người kiểm tra. Trong 50 tin đầu, `khac` là **6/50 = 12%**, vượt mục tiêu dưới 10%; trên 300 tin là **53/300 = 17,7%**. Không gộp hay đổi nhãn chỉ để đạt ngưỡng; cần xem lại cách thiết kế bộ B với nhóm.

Đối chiếu nhãn A trong 53 tin `khac` của mẫu 300 cho thấy 27 tin là `coc_loc`, 25 tin là `ngoai_bai` và một tin là `dap_ngan`. Các nhóm này cho thấy vì sao cần xem lại trường hợp không thể xác định nhu cầu và trường hợp không nhằm học tập. Số đếm sử dụng nhãn A do model tạo, nên cần đọc nội dung và ngữ cảnh trước khi sửa nhãn B. Không thể suy ra phân loại nhu cầu chỉ từ nhãn A.

Rà lại nội dung 53 tin trong mẫu cho thấy nhóm này có lời chào hoặc xác nhận ngắn, câu không rõ ý, yêu cầu ngoài bài và câu thử hành vi của trợ giảng. Một số tin có thể liên quan đến việc học nhưng thiếu ngữ cảnh để xác định nhu cầu, ví dụ T00352 và T00393. Cần xem ngữ cảnh trước khi chuyển chúng sang nhóm nhu cầu học. Chưa gắn lại 300 tin nên tỷ lệ `khac` vẫn là 17,7%; không thể khẳng định bộ B đạt ngưỡng dưới 10%.
