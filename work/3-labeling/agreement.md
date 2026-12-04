# Độ khớp (Chặng 3)

## Kết quả AI chạy thử — chưa có ground truth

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

Nhãn B: `hieu_khai_niem` 136, `khac` 53, `phan_hoi_thao_luan` 38, `dinh_huong_lop` 28, `lam_bai` 26, `vi_du_ung_dung` 14, `tai_khoan_ky_thuat` 5. `khac` là 17,7%, chưa đạt mục tiêu bộ B. Lượt mẫu ban đầu thiếu tin trước; chỉ 11 trường hợp nghi hỏi tiếp được bổ sung ngữ cảnh, trong đó sửa 6 nhãn. Phân bố này là **thử nghiệm chưa được xác thực**, có thể bỏ sót tin hỏi sâu và sai nhãn khác.

Độ khớp người–người, model–người, ba lỗi đã xác nhận và so sánh v1/v2 **chưa tính được** vì các nhãn trong ba cột hiện do AI tạo. Không coi nhãn AI làm đáp án chuẩn. Hai thành viên cần tự gắn độc lập rồi chốt; sau đó so AI v1 với 15 tin đầu, phân tích lỗi, sửa prompt và đánh giá trên 15 tin sau. Bảng nhầm lẫn của hai lượt AI được mô tả ở phần cập nhật bên dưới.

Phân bố nhãn A thử nghiệm đã được thêm vào dashboard. Kết quả tự rà 30 tin của cùng trợ lý được lưu riêng. [Dashboard](../dashboard/dashboard.png) · [Tự rà](ai-review-30.md).

`python work/analysis/evaluate_chat_labels.py` kiểm tra mã tin, đếm số dòng đã gắn nhãn thật và tính độ khớp, bảng nhầm lẫn, danh sách mã bất đồng khi phiếu có đủ ba cột nhãn.

| So sánh | Khớp / 30 | % |
|---|---|---|
| Hai lượt AI trong các cột trên phiếu | 28/30 | 93,3% |
| Model v1 với nhãn tham chiếu do AI tạo | 28/30 | 93,3% |
| Model v2 trên 15 tin cuối, so nhãn tham chiếu AI | 14/15 | 93,3% |

Trên cùng 15 tin cuối, v1 khớp nhãn tham chiếu AI 13/15 (86,7%). Lượt v2 được thực hiện sau khi Codex đã nhìn thấy các nhãn trước, nên hai tỷ lệ chỉ mô tả lượt rà thăm dò, không phải đánh giá mù hay độ chính xác so với người. T00350 được v2 gắn `coc_loc` vì ngữ cảnh có sẵn không xác định rõ chủ đề học, còn lượt AI tham chiếu gắn `hoi_sau`. Cần thêm ngữ cảnh và nhãn độc lập để phân xử. Xem [prompt và giới hạn](prompt.md).

## Bảng nhầm lẫn thử nghiệm (prompt v1)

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

## Các tin bất đồng

Hai trường hợp bất đồng giữa các lượt AI được nêu ở phần cập nhật bên dưới. Chưa xác nhận được ba lỗi bằng nhãn chốt của hai thành viên.

## Phân bố nhãn trên toàn bộ (hoặc mẫu)


## Cap nhat 4/12 (nhan do AI gan, duoc coach cho phep dung AI)

> Luu y trung thuc: theo xac nhan cua nhom, lab coach cho phep dung AI. `nhan_nguoi_1` va `nhan_chot` do tro ly AI (Antigravity) gan thu cong theo codebook A. `nhan_nguoi_2` la ket qua gan truoc do cua Codex (v1). Day KHONG phai hai nguoi doc lap; Hung va Hieu can doc lai va tu bao ve.

| So sanh | Khop / 30 |
|---|---|
| AI gan lan 1 voi AI gan lan 2 (thay cho nguoi-nguoi) | 28/30 (93,3%) |
| Model (prompt v1) voi nhan chot | 28/30 (93,3%) |
| v1 tren 15 tin dau / 15 tin sau | 15/15 va 13/15 |
| Prompt v2 tren 15 tin sau | 14/15 so voi nhan tham chieu AI, khong mu |

Bang nham lan v1: hang la nhan chot, cot la model; hai o sai: `coc_loc`->`tu_hoi` (1), `hoi_sau`->`tu_hoi` (1); cac o con lai nam tren duong cheo.

## Tin model gan sai (chi co 2 tin, khong du 3)
| Ma tin | Nhan chot | Model gan | Vi sao |
|---|---|---|---|
| T01301 | coc_loc | tu_hoi | Tin ngan "phan pdf" khong ro y; dinh nghia coc_loc/tu_hoi mo ho voi tin 2 chu |
| T00350 | hoi_sau | tu_hoi | Thieu ngu canh: tin truoc cua cung nguoi la lenh he thong, "the phai lam sao" noi tiep y do |
