# Đáp án Game 1 - Khu Rừng Sói Đen

## Tổng quan

Vì game sử dụng hàm `random.randint()` để sinh số bí mật mỗi lần chạy, **không có đáp án cố định** cho game này. Mỗi lần chơi là một bộ số hoàn toàn khác nhau, tùy thuộc vào số ngẫu nhiên mà Python tạo ra.

Số bí mật được tạo bằng dòng:

```python
secret = random.randint(1, max_number)
```

Trong đó `max_number` thay đổi theo level:

- **Level 1**: số bí mật từ `1` đến `30`
- **Level 2**: số bí mật từ `1` đến `40`
- **Level 3**: số bí mật từ `1` đến `50`

Vì vậy, không có một con số cố định nào là "đáp án" cho cả game.

---

## Cách biết đáp án khi test

Khi cần test luồng thắng (win path), bạn có thể **tạm thêm một dòng debug** để xem số bí mật mà Python sinh ra, rồi nhập đúng số đó để đi qua cửa ải.

### Cách thêm dòng debug

Trong hàm `play_round()`, ngay sau dòng tạo số bí mật:

```python
secret = random.randint(1, max_number)
```

Thêm dòng:

```python
secret = random.randint(1, max_number)
print("DEBUG secret =", secret)  # Dòng này chỉ dùng khi TEST
```

### Ví dụ khi chạy game có debug

Khi bạn chạy game, terminal sẽ hiện dòng như:

```
=== Cửa Ải 1 : Sói Đen Giữ Cổng ===
Sói Đen đã giấu một con số từ 1 đến 30.
Bạn có 7 lượt đoán. Nhập q để thoát.
DEBUG secret = 17
Lượt 1/7 - Dự đoán của bạn:
```

Dòng `DEBUG secret = 17` cho biết số bí mật của level 1 là **17**. Nhập `17` để thắng level 1.

Làm tương tự cho level 2 và level 3.

### Sau khi test xong

**Bắt buộc phải xóa dòng debug** trước khi chia sẻ hoặc nộp bài:

```python
# XÓA dòng này:
# print("DEBUG secret =", secret)
```

Nếu không xóa, người chơi sẽ thấy đáp án ngay trên màn hình và mất vui khi chơi.

---

## Đáp án cho từng level

Đáp án thực tế chính là số hiện ở dòng debug `DEBUG secret = ...`.

Khi chạy game với debug, terminal sẽ hiển thị đáp án mỗi level, ví dụ:

```
DEBUG secret = 17    <-- đáp án level 1
DEBUG secret = 33    <-- đáp án level 2
DEBUG secret = 41    <-- đáp án level 3
```

Bạn nhập lần lượt `17`, `33`, `41` để thắng cả 3 level.

---

## Cách test thắng nhanh

1. Mở file `game1_soi_den_doan_so.py`
2. Thêm dòng `print("DEBUG secret =", secret)` ngay sau dòng `secret = random.randint(1, max_number)` trong hàm `play_round()`
3. Lưu file
4. Chạy game: `python game1_soi_den_doan_so.py`
5. Ở mỗi level, nhìn dòng `DEBUG secret = ...` trong terminal
6. Nhập đúng số đó
7. Lặp lại cho đủ 3 level
8. Nếu điểm cuối cùng là **30** và hiện thông báo nhận Mảnh Bản Đồ 1, tức là luồng thắng chạy đúng
9. **Xóa dòng debug** sau khi test xong
10. Chạy lại `python -m py_compile game1_soi_den_doan_so.py` để xác nhận không có lỗi

---

## Cách test thua

1. Không cần thêm dòng debug
2. Chạy game: `python game1_soi_den_doan_so.py`
3. Nhập sai liên tục 7 lượt ở bất kỳ level nào
4. Kết quả mong muốn:
   - Game báo "Bạn đã hết lượt"
   - Game hiện số bí mật
   - Game in kết quả cuối (điểm < 30)
   - Game kết thúc an toàn, không crash

---

## Cách test nhập sai dữ liệu

Chạy game, rồi thử nhập lần lượt các giá trị sau:

### Test 1: Nhập chữ thay vì số

Input:
```
abc
```

Kết quả mong muốn:
```
Vui lòng nhập một số nguyên, hoặc nhập q để thoát.
```

Trạng thái: **PASS** nếu game không crash và hiện đúng thông báo.

### Test 2: Nhập số nhỏ hơn giới hạn

Input:
```
-1
```

Kết quả mong muốn:
```
Số phải >= 1.
```

Trạng thái: **PASS** nếu game không crash và hiện đúng thông báo.

### Test 3: Nhập số lớn hơn giới hạn

Input:
```
999
```

Kết quả mong muốn (level 1 giới hạn 30):
```
Số phải <= 30.
```

Trạng thái: **PASS** nếu game không crash và hiện đúng thông báo.

### Test 4: Thoát bằng q

Input:
```
q
```

Kết quả mong muốn:
```
Bạn rời khỏi khu rừng. Hẹn gặp lại!
=== KẾT QUẢ ===
Điểm của [tên]: [số điểm hiện tại]
```

Trạng thái: **PASS** nếu game thoát an toàn, không crash, và in kết quả.

---

## Tổng kết

- Game **không có đáp án cố định** vì dùng số ngẫu nhiên
- Để test thắng: thêm dòng debug `print("DEBUG secret =", secret)` rồi nhập đúng số hiện ra
- Để test thua: nhập sai đủ 7 lượt
- Để test nhập sai: nhập chữ, số âm, số quá lớn, `q`
- **Sau khi test xong phải xóa dòng debug**
