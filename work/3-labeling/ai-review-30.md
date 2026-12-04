# Rà soát AI lần hai trên 30 tin

Đây là lượt rà soát lại bởi cùng trợ lý đã gắn nhãn AI lần một; không độc lập và không đại diện cho hai thành viên. Không dùng kết quả này làm nhãn chốt hoặc tính độ chính xác của model.

Lượt rà soát đọc lại nội dung và ngữ cảnh được cung cấp trên phiếu. Các nhãn được ghi trong `model-hand-review.csv`; 29/30 nhãn A giữ nguyên và một nhãn được xem lại:

| Mã tin | AI lượt một | AI rà lại | Lý do |
|---|---|---|---|
| T00350 | `tu_hoi` | `coc_loc` | Tin hiện tại và lượt trước không đủ xác định đang hỏi về chủ đề học nào; cần xem thêm câu trả lời trung gian. Đây là lựa chọn tạm, có thể đổi khi có đủ ngữ cảnh. |

Lượt hai cũng chuyển nhãn B của T00350 từ `hieu_khai_niem` sang `khac` vì không xác định được nhu cầu từ ngữ cảnh hiện có. Kết quả giống nhau ở 29/30 nhãn A và 29/30 nhãn B phản ánh cùng trợ lý xem lại kết quả trước, **không phải** mức khớp giữa hai người hay đánh giá mù.

Vẫn cần hai người tự gắn nhãn độc lập rồi chốt; sau đó mới đo model với nhãn chốt và lập bảng nhầm lẫn theo đề.
