# Độ khớp (Chặng 3)

## Thành viên rà phiếu

Hùng xác nhận đã đọc cả 30 tin và đồng ý với toàn bộ nhãn ở cột `nhan_nguoi_1`. Theo xác nhận của Hùng, Hiếu cũng đã đọc và đồng ý với toàn bộ nhãn ở cột `nhan_nguoi_2`. Hai cột này được AI điền trước khi thành viên rà, do đó mức khớp **28/30 (93,3%)** là mức khớp giữa hai bộ nhãn đã được thành viên chấp nhận sau khi xem nhãn có sẵn. Kết quả không chứng minh hai lượt gắn nhãn mù, độc lập từ đầu. Hùng chọn nhãn chốt `tu_hoi` cho hai trường hợp bất đồng T01301 và T00350. 28 nhãn chốt còn lại được giữ theo nhãn AI ban đầu trùng với hai cột đã được xác nhận.

Sau cập nhật này, model v1 trùng nhãn chốt **30/30**. Hai cột nhãn ban đầu vẫn khớp nhau **28/30**. Model v2 trên 15 tin cuối trùng nhãn chốt **13/15**. Các con số chịu ảnh hưởng của việc các nhãn được AI điền trước và v2 đã thấy nhãn cũ. Hai phép so sánh bên dưới phản ánh mốc tham chiếu AI ban đầu, trước quyết định mới của Hùng.

Trên cùng 15 tin cuối, v1 khớp **15/15**, còn v2 khớp **13/15** với nhãn chốt hiện tại. Hai bất đồng của v2 là T01301 và T00350: v2 chọn `coc_loc`, còn nhãn chốt là `tu_hoi`. Lượt thử v2 không mù và không cho phép kết luận chất lượng tổng quát của prompt.

### Đánh giá theo nhãn chốt hiện tại

| Phạm vi | Kết quả | Tỷ lệ | Cách đọc |
|---|---:|---:|---|
| Hai cột thành viên xác nhận sau khi xem nhãn có sẵn | 28/30 | 93,3% | Không đo độ khớp gắn nhãn độc lập từ đầu. |
| v1 so với nhãn chốt, cả 30 tin | 30/30 | 100% | Nhãn chốt chịu ảnh hưởng từ các nhãn có sẵn, trong đó cột người 2 là kết quả v1. |
| v1 so với nhãn chốt, 15 tin cuối | 15/15 | 100% | Cùng tập 15 tin với phép so v2. |
| v2 so với nhãn chốt, 15 tin cuối | 13/15 | 86,7% | Lượt v2 đã thấy nhãn trước, vì vậy không phải phép thử mù trên tập giữ lại. |

Hai trường hợp v2 khác nhãn chốt đều là nhãn `tu_hoi` theo quyết định của Hùng và `coc_loc` theo v2. T01301 là một mảnh câu ngắn có thể cần lượt trước để hiểu mục đích. T00350 thiếu đủ ngữ cảnh để xác định câu hỏi có tiếp nối nội dung học hay không. Đây là bất đồng so với nhãn chốt, cần kiểm tra ngữ cảnh trước khi kết luận model sai về bản chất.

Vì v1 trùng nhãn chốt cả 30 tin, không có ba lỗi v1 để phân tích trên phiếu hiện tại. Không thể rút ra độ chính xác độc lập của model từ mẫu và nhãn hiện có.

### Bảng đối chiếu v1 với nhãn chốt hiện tại

Hàng là nhãn chốt hiện tại, cột là nhãn v1. Số khớp không phải ước lượng độ chính xác độc lập vì các nhãn được AI điền trước khi hai thành viên rà.

| | coc_loc | ngoai_bai | bam_nut | dap_ngan | tu_hoi | hoi_sau | neu_y_rieng |
|---|---:|---:|---:|---:|---:|---:|---:|
| coc_loc | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| ngoai_bai | 0 | 3 | 0 | 0 | 0 | 0 | 0 |
| bam_nut | 0 | 0 | 5 | 0 | 0 | 0 | 0 |
| dap_ngan | 0 | 0 | 0 | 3 | 0 | 0 | 0 |
| tu_hoi | 0 | 0 | 0 | 0 | 13 | 0 | 0 |
| hoi_sau | 0 | 0 | 0 | 0 | 0 | 3 | 0 |
| neu_y_rieng | 0 | 0 | 0 | 0 | 0 | 0 | 2 |

## Kết quả AI chạy thử và tham chiếu ban đầu

Codex gắn nhãn [300 tin mẫu](labels.csv) và [30 tin phiếu](model-hand-v1.csv). Chọn mẫu seed 20, sau lọc `dev` và `labcoach-k3`. Kiểm tra có **300 mã duy nhất**, đúng mẫu đã chọn; các tin khớp hai mẫu nút có nhãn A `bam_nut`. Có 6 tin trùng giữa hai tập, cả 6 trùng nhãn A và B giữa hai lượt gắn của cùng trợ lý. Đây là kiểm tra tính nhất quán trên 6 tin, **không phải độ chính xác, không độc lập và không thay thế nhãn người**.

| Nhãn A | Số trong 300 | Tỷ lệ |
|---|---:|---:|
| `tu_hoi` | 127 | 42,3% |
| `bam_nut` | 66 | 22,0% |
| `dap_ngan` | 30 | 10,0% |
| `coc_loc` | 27 | 9,0% |
| `ngoai_bai` | 26 | 8,7% |
| `neu_y_rieng` | 18 | 6,0% |
| `hoi_sau` | 6 | 2,0% |

Nhãn B ban đầu: `hieu_khai_niem` 136, `khac` 53, `phan_hoi_thao_luan` 38, `dinh_huong_lop` 28, `lam_bai` 26, `vi_du_ung_dung` 14, `tai_khoan_ky_thuat` 5. Sau khi rà hai tin thuộc mẫu thiết kế, `labels.csv` có 51/300 tin `khac` (17%) và 2 tin `thu_nghiem_tro_ly`. Trên 50 tin thiết kế, `khac` giảm từ 6/50 xuống 4/50 (8%). Chưa rà lại toàn bộ 300 tin theo nhãn mới. Lượt mẫu ban đầu thiếu tin trước; chỉ 11 trường hợp nghi hỏi tiếp được bổ sung ngữ cảnh, trong đó sửa 6 nhãn. Phân bố này là **thử nghiệm chưa được xác thực**, có thể bỏ sót tin hỏi sâu và sai nhãn khác.

Chưa có độ khớp của hai lượt gắn nhãn mù độc lập và chưa xác nhận ba lỗi bằng nhãn chốt của hai thành viên. Bảng nhầm lẫn và phép so sánh v1/v2 thăm dò với nhãn tham chiếu AI được trình bày bên dưới; chúng không đo độ chính xác với nhãn người độc lập.

Phân bố nhãn A thử nghiệm đã được thêm vào dashboard. Kết quả tự rà 30 tin của cùng trợ lý được lưu riêng. [Dashboard](../dashboard/dashboard.png) · [Tự rà](ai-review-30.md).

`python work/analysis/evaluate_chat_labels.py` kiểm tra mã tin, đếm số dòng đã gắn nhãn thật và tính độ khớp, bảng nhầm lẫn, danh sách mã bất đồng khi phiếu có đủ ba cột nhãn.

| So sánh | Khớp / 30 | % |
|---|---|---|
| Hai lượt AI trong các cột trên phiếu | 28/30 | 93,3% |
| Model v1 với nhãn tham chiếu do AI tạo | 28/30 | 93,3% |
| Model v2 trên 15 tin cuối, so nhãn tham chiếu AI | 14/15 | 93,3% |

Trên cùng 15 tin cuối, v1 khớp nhãn tham chiếu AI 13/15 (86,7%). Lượt v2 được thực hiện sau khi Codex đã nhìn thấy các nhãn trước, nên hai tỷ lệ chỉ mô tả lượt rà thăm dò, không phải đánh giá mù hay độ chính xác so với người. T00350 được v2 gắn `coc_loc` vì ngữ cảnh có sẵn không xác định rõ chủ đề học, còn lượt AI tham chiếu gắn `hoi_sau`. Cần thêm ngữ cảnh và nhãn độc lập để phân xử. Xem [prompt và giới hạn](prompt.md).

## Bảng nhầm lẫn theo tham chiếu AI ban đầu (prompt v1)

Hàng là nhãn tham chiếu do AI tạo, cột là nhãn model v1. Đây chưa phải bảng so với nhãn chốt của hai thành viên.

| | coc_loc | ngoai_bai | bam_nut | dap_ngan | tu_hoi | hoi_sau | neu_y_rieng |
|---|---|---|---|---|---|---|---|
| coc_loc | 1 | 0 | 0 | 0 | 1 | 0 | 0 |
| ngoai_bai | 0 | 3 | 0 | 0 | 0 | 0 | 0 |
| bam_nut | 0 | 0 | 5 | 0 | 0 | 0 | 0 |
| dap_ngan | 0 | 0 | 0 | 3 | 0 | 0 | 0 |
| tu_hoi | 0 | 0 | 0 | 0 | 11 | 0 | 0 |
| hoi_sau | 0 | 0 | 0 | 0 | 1 | 3 | 0 |
| neu_y_rieng | 0 | 0 | 0 | 0 | 0 | 0 | 2 |

## Các tin bất đồng với tham chiếu AI ban đầu

Hai trường hợp bất đồng giữa các lượt AI được nêu ở phần cập nhật bên dưới. Chưa xác nhận được ba lỗi bằng nhãn chốt của hai thành viên.

## Phân bố nhãn trên toàn bộ (hoặc mẫu)


## Kết quả lưu tại thời điểm 4/12, trước khi Hùng chọn nhãn chốt mới

> Theo ghi nhận trong bài, lab coach cho phép dùng AI. `nhan_nguoi_1` và `nhan_chot` ban đầu do AI Antigravity gắn, `nhan_nguoi_2` là kết quả AI Codex v1. Xác nhận rà sau đó của hai thành viên được ghi ở đầu tài liệu.

| So sanh | Khop / 30 |
|---|---|
| AI gan lan 1 voi AI gan lan 2 (thay cho nguoi-nguoi) | 28/30 (93,3%) |
| Model (prompt v1) voi nhan chot | 28/30 (93,3%) |
| v1 tren 15 tin dau / 15 tin sau | 15/15 va 13/15 |
| Prompt v2 tren 15 tin sau | 14/15 so voi nhan tham chieu AI, khong mu |

Bang nham lan v1: hang la nhan chot, cot la model; hai o sai: `coc_loc`->`tu_hoi` (1), `hoi_sau`->`tu_hoi` (1); cac o con lai nam tren duong cheo.

## Hai tin bất đồng với nhãn tham chiếu AI ban đầu
Hai nhãn tham chiếu trong bảng này đã được thay bằng `tu_hoi` theo quyết định mới của Hùng. Vì vậy, đây không phải hai lỗi của v1 so với nhãn chốt hiện tại.
| Ma tin | Nhan tham chieu AI ban dau | Model gan | Ly do bat dong |
|---|---|---|---|
| T01301 | coc_loc | tu_hoi | Tin ngan "phan pdf" khong ro y; dinh nghia coc_loc/tu_hoi mo ho voi tin 2 chu |
| T00350 | hoi_sau | tu_hoi | Thieu ngu canh: tin truoc cua cung nguoi la lenh he thong, "the phai lam sao" noi tiep y do |
