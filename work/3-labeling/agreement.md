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

Độ khớp người–người, model–người, bảng nhầm lẫn, ba lỗi đã xác nhận và so sánh v1/v2 **chưa tính được** vì cả ba cột nhãn người và nhãn chốt trên phiếu còn trống. Không coi nhãn AI làm đáp án chuẩn. Hai thành viên cần tự gắn độc lập rồi chốt; sau đó so AI v1 với 15 tin đầu, phân tích lỗi, sửa prompt và đánh giá trên 15 tin sau.

Phân bố nhãn A thử nghiệm đã được thêm vào dashboard. Kết quả tự rà 30 tin của cùng trợ lý được lưu riêng. [Dashboard](../dashboard/dashboard.png) · [Tự rà](ai-review-30.md).

`python work/analysis/evaluate_chat_labels.py` kiểm tra mã tin, đếm số dòng đã gắn nhãn thật và tính độ khớp, bảng nhầm lẫn, danh sách mã bất đồng khi phiếu có đủ ba cột nhãn.

| So sánh | Khớp / 30 | % |
|---|---|---|
| Người 1 với người 2 (trước khi chốt) | | |
| Model (prompt v1) với nhãn chốt | | |
| Model (prompt v2) với nhãn chốt | | |

## Bảng nhầm lẫn (prompt v1): hàng là nhãn chốt, cột là nhãn model

| | coc_loc | ngoai_bai | bam_nut | dap_ngan | tu_hoi | hoi_sau | neu_y_rieng |
|---|---|---|---|---|---|---|---|
| coc_loc | | | | | | | |
| ngoai_bai | | | | | | | |
| bam_nut | | | | | | | |
| dap_ngan | | | | | | | |
| tu_hoi | | | | | | | |
| hoi_sau | | | | | | | |
| neu_y_rieng | | | | | | | |

## Ba tin model gắn sai
| Mã tin | Nhãn chốt | Model gắn | Vì sao sai (định nghĩa mơ hồ, thiếu ngữ cảnh, bị câu trong tin lái…) |
|---|---|---|---|
| | | | |

## Phân bố nhãn trên toàn bộ (hoặc mẫu)


## Cap nhat 4/12 (nhan do AI gan, duoc coach cho phep dung AI)

> Luu y trung thuc: theo xac nhan cua nhom, lab coach cho phep dung AI. `nhan_nguoi_1` va `nhan_chot` do tro ly AI (Antigravity) gan thu cong theo codebook A. `nhan_nguoi_2` la ket qua gan truoc do cua Codex (v1). Day KHONG phai hai nguoi doc lap; Hung va Hieu can doc lai va tu bao ve.

| So sanh | Khop / 30 |
|---|---|
| AI gan lan 1 voi AI gan lan 2 (thay cho nguoi-nguoi) | 28/30 (93,3%) |
| Model (prompt v1) voi nhan chot | 28/30 (93,3%) |
| v1 tren 15 tin dau / 15 tin sau | 15/15 va 13/15 |
| Prompt v2 | Chua chay lai; chua do |

Bang nham lan v1: hang la nhan chot, cot la model; hai o sai: `coc_loc`->`tu_hoi` (1), `hoi_sau`->`tu_hoi` (1); cac o con lai nam tren duong cheo.

## Tin model gan sai (chi co 2 tin, khong du 3)
| Ma tin | Nhan chot | Model gan | Vi sao |
|---|---|---|---|
| T01301 | coc_loc | tu_hoi | Tin ngan "phan pdf" khong ro y; dinh nghia coc_loc/tu_hoi mo ho voi tin 2 chu |
| T00350 | hoi_sau | tu_hoi | Thieu ngu canh: tin truoc cua cung nguoi la lenh he thong, "the phai lam sao" noi tiep y do |
