# Điểm dừng · Chặng 3, Bước 2

Hai thành viên tự làm phần này, không dùng AI. Xem [bộ nhãn A và luật phân xử](../../docs/3-chat-labeling.md).

1. Mỗi người đọc đủ 30 dòng trong `data/hand_label_sheet.csv`, kể cả lượt trước khi có, rồi điền cột của mình (`nhan_nguoi_1` / `nhan_nguoi_2`) **độc lập**, không nhìn nhãn của người kia.
2. Khi cả hai đã xong, đếm số dòng cùng nhãn trên 30 **trước khi** trao đổi. Đem các mã tin bất đồng vào buổi thảo luận. Với mỗi mã, mỗi người giải thích dấu hiệu mình dùng; đối chiếu luật phân xử trước khi chọn một nhãn chung.
3. Ghi nhãn thống nhất vào `nhan_chot`, lý do ở `ghi_chu`. Ghi độ khớp ban đầu vào `agreement.md`; chép mã và các cột nhãn vào `hand-labels.csv`, không chép nguyên văn tin vào `work/`.

**Hiện trạng:** các cột trong `hand-labels.csv` đã được điền bằng hai lượt AI, chưa phải nhãn độc lập của hai thành viên. Đã có bộ B và nhãn AI thử nghiệm cho 300 tin cùng 30 tin phiếu; xem [độ khớp và giới hạn](agreement.md). Nhãn `khac` còn vượt ngưỡng, và do thiếu ngữ cảnh trong lượt đầu, nhãn AI chưa được xác thực. Chặng 4 đã có phân tích bốn hồ sơ do AI thực hiện; chưa có xác nhận mỗi thành viên tự đọc hai hồ sơ.
