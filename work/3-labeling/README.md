# Điểm dừng · Chặng 3, Bước 2

Hai thành viên tự làm phần này, không dùng AI. Xem [bộ nhãn A và luật phân xử](../../docs/3-chat-labeling.md).

1. Mỗi người đọc đủ 30 dòng trong `data/hand_label_sheet.csv`, kể cả lượt trước khi có, rồi điền cột của mình (`nhan_nguoi_1` / `nhan_nguoi_2`) **độc lập**, không nhìn nhãn của người kia.
2. Khi cả hai đã xong, đếm số dòng cùng nhãn trên 30 **trước khi** trao đổi. Đem các mã tin bất đồng vào buổi thảo luận. Với mỗi mã, mỗi người giải thích dấu hiệu mình dùng; đối chiếu luật phân xử trước khi chọn một nhãn chung.
3. Ghi nhãn thống nhất vào `nhan_chot`, lý do ở `ghi_chu`. Ghi độ khớp ban đầu vào `agreement.md`; chép mã và các cột nhãn vào `hand-labels.csv`, không chép nguyên văn tin vào `work/`.

**Hiện trạng:** Hùng xác nhận đã đọc và đồng ý với 30 nhãn ở cột người 1, đồng thời cho biết Hiếu đã đọc và đồng ý với 30 nhãn ở cột người 2. Các nhãn này được AI điền trước khi hai thành viên rà. Xem [độ khớp và giới hạn](agreement.md). Hai trường hợp bất đồng chưa được xác nhận là đã thảo luận và chốt. Nhãn `khac` của bộ B còn vượt ngưỡng. Chặng 4 đã có phân tích bốn hồ sơ do AI thực hiện; chưa có xác nhận mỗi thành viên tự đọc hai hồ sơ.
