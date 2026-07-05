# README - Khu Rừng Sói Đen - Game đoán số

## 1. Giới thiệu

**Khu Rừng Sói Đen** là game Python terminal dành cho người mới học lập trình. Game chạy hoàn toàn trong cửa sổ terminal, không cần giao diện đồ họa, không cần cài thư viện ngoài. Chỉ cần Python 3.10 trở lên là chạy được ngay.

Game thuộc chuỗi **CodeFit Quest** - bộ 4 game Python terminal được thiết kế để học viên vừa chơi vừa học các khái niệm lập trình cơ bản.

---

## 2. Cốt truyện

Người chơi là một học viên mới của **Học viện CodeFit**. Để được vào học viện, người chơi phải vượt qua Khu Rừng Sói Đen - một khu rừng bí ẩn do Sói Đen canh giữ.

Sói Đen không đánh nhau bằng sức mạnh. Sói Đen đố bằng **mật số**. Mỗi cửa ải trong rừng giấu một con số bí mật. Người chơi phải đoán đúng số đó trong giới hạn lượt để được đi tiếp.

Khu rừng có **3 cửa ải** (3 level). Mỗi cửa ải khó hơn một chút (số bí mật nằm trong khoảng lớn hơn). Hoàn thành đủ 3 cửa, người chơi sẽ nhận được **Mảnh Bản Đồ 1** mang biểu tượng **Vòng Lặp** - mảnh đầu tiên trong hành trình chinh phục Python.

---

## 3. Người học sẽ học được gì?

Sau khi tự viết lại game này, người học sẽ nắm vững các khái niệm:

- **`print()`** - in nội dung ra màn hình terminal
- **`input()`** - nhận dữ liệu từ người dùng
- **Biến (variable)** - cách lưu trữ dữ liệu vào biến để tái sử dụng
- **Kiểu số nguyên `int`** - phân biệt số nguyên với chuỗi ký tự
- **`if`, `elif`, `else`** - rẽ nhánh điều kiện, kiểm tra đúng/sai
- **Vòng lặp `for`** - lặp lại hành động với số lần xác định
- **`try/except`** - xử lý lỗi khi người dùng nhập sai định dạng
- **Thư viện `random`** - sinh số ngẫu nhiên
- **Hàm (function)** - chia chương trình thành các khối logic nhỏ, dễ quản lý
- **Cách tổ chức chương trình** - dùng `main()` và `if __name__ == "__main__":` để chương trình chạy đúng khi được import hay chạy trực tiếp

---

## 4. Cấu trúc thư mục

```
D:\FPTU_SUPPORT\CODEFIT\codefit-game\codefit-game-1\
│
├── README.md                      # File này - thông tin tổng quan dự án
├── README.docx                    # Bản Word của README
├── game1_soi_den_doan_so.py       # File code game chính
├── requirements.txt                # Ghi chú không cần thư viện ngoài
│
└── docs/
    ├── PLAN.md                    # Kế hoạch triển khai dự án
    ├── PLAN.docx                  # Bản Word của PLAN
    ├── HUONG_DAN_TU_VIET_GAME.md  # Hướng dẫn tự viết game chi tiết từng bước
    ├── HUONG_DAN_TU_VIET_GAME.docx
    ├── DAP_AN_GAME.md            # Đáp án game và cách test
    ├── DAP_AN_GAME.docx
    ├── TEST_REPORT.md            # Báo cáo kết quả test
    └── TEST_REPORT.docx
```

**Mỗi file `.md` có file `.docx` tương ứng** - cùng nội dung, khác định dạng.

---

## 5. Cách cài đặt

### Bước 1: Kiểm tra Python đã cài chưa

Mở terminal (PowerShell hoặc CMD) và chạy:

```bash
python --version
```

Nếu thấy dòng như `Python 3.10.x` hoặc `Python 3.11.x` là đã cài rồi.

Nếu máy dùng lệnh `python3`, chạy:

```bash
python3 --version
```

Nếu chưa cài, tải Python tại https://www.python.org/downloads/

### Bước 2: Tải code từ GitHub

Nếu code nằm trên GitHub, clone về bằng lệnh:

```bash
git clone https://github.com/<username>/<repo-name>.git
cd <repo-name>
```

Sau khi clone, đi vào thư mục dự án:

```bash
cd "D:\FPTU_SUPPORT\CODEFIT\codefit-game\codefit-game-1"
```

### Bước 3: Đi vào thư mục dự án

```bash
cd "D:\FPTU_SUPPORT\CODEFIT\codefit-game\codefit-game-1"
```

### Bước 4: Chạy game

```bash
python game1_soi_den_doan_so.py
```

Hoặc nếu máy dùng `python3`:

```bash
python3 game1_soi_den_doan_so.py
```

Game sẽ khởi động ngay trong terminal.

---

## 6. Cách chơi

1. **Nhập tên** - Game chào và bắt đầu cốt truyện. Gõ tên của bạn rồi nhấn Enter.

2. **Đoán số ở mỗi cửa ải** - Game cho biết số bí mật nằm trong khoảng nào. Nhập một số nguyên rồi nhấn Enter.

3. **Đọc phản hồi của game**:
   - Nếu game báo **"Số bí mật lớn hơn"** → số bạn nhập nhỏ hơn đáp án, thử số lớn hơn.
   - Nếu game báo **"Số bí mật nhỏ hơn"** → số bạn nhập lớn hơn đáp án, thử số nhỏ hơn.
   - Nếu game báo **"Chính xác!"** → bạn đoán đúng, qua cửa ải tiếp theo.

4. **Giới hạn lượt** - Mỗi cửa ải có tối đa **7 lượt đoán**. Hết lượt mà chưa đoán đúng thì thua ở cửa đó.

5. **Nhập `q` để thoát** - Gõ `q`, `quit`, `thoat`, hoặc `exit` bất cứ lúc nào để rời khỏi game an toàn.

6. **Thắng game** - Đoán đúng ở cả 3 cửa ải → nhận **Mảnh Bản Đồ 1** và 30 điểm.

---

## 7. Cách tự viết game từ đầu

Nếu bạn muốn tự tay viết lại game thay vì chỉ chạy, hãy đọc file:

```
docs/HUONG_DAN_TU_VIET_GAME.md
```

File này hướng dẫn chi tiết từng bước, từ việc tạo file Python mới, import thư viện, viết từng hàm một, đến cách ghép code và chạy thử. Mỗi bước đều có giải thích ngắn gọn tại sao cần làm như vậy, giúp người mới hiểu bản chất chứ không chỉ copy-paste.

Tóm ngắn các bước chính:

1. Tạo file `game1_soi_den_doan_so.py`
2. `import random`
3. Viết hàm `ask_int()` - nhập số an toàn với try/except
4. Viết hàm `play_round(level)` - xử lý một cửa ải
5. Viết hàm `main()` - điều phối toàn bộ game
6. Thêm `if __name__ == "__main__": main()`
7. Chạy và test

---

## 8. Đáp án game / cách test thắng

Vì game dùng `random.randint()` để sinh số bí mật mỗi lần chạy, **không có đáp án cố định**. Mỗi lần chơi là một bộ số khác nhau.

### Cách biết đáp án khi test

Để test luồng thắng nhanh, bạn có thể tạm thêm dòng debug ngay sau dòng tạo số bí mật trong hàm `play_round()`:

```python
def play_round(level):
    max_number = 20 + level * 10
    secret = random.randint(1, max_number)
    print("DEBUG secret =", secret)  # <-- THÊM DÒNG NÀY ĐỂ TEST
    # ... phần còn lại giữ nguyên
```

Khi chạy game, terminal sẽ hiện số bí mật. Nhập đúng số đó để đi qua cửa ải. Lặp lại cho đủ 3 level.

**Quan trọng:** Sau khi test xong, **phải xóa dòng debug này** trước khi chia sẻ game cho người khác, để không lộ đáp án.

File `docs/DAP_AN_GAME.md` có hướng dẫn chi tiết hơn về cách test thắng, test thua, và test nhập sai.

---

## 9. Cách test

### Test cú pháp (không chạy game, chỉ kiểm tra lỗi)

```bash
python -m py_compile game1_soi_den_doan_so.py
```

Nếu không có thông báo lỗi nào thì cú pháp Python đúng.

### Chạy game bình thường

```bash
python game1_soi_den_doan_so.py
```

### Test các trường hợp nhập sai

Trong khi chơi, thử nhập:

- `abc` - nhập chữ thay vì số → game báo lỗi nhẹ nhàng
- `-1` - số âm → game báo phải nhập số lớn hơn bằng 1
- `999` - số lớn hơn giới hạn → game báo phải nhập số nhỏ hơn giới hạn
- `q` - thoát giữa chừng → game kết thúc an toàn

---

## 10. Gợi ý nâng cấp

Sau khi hoàn thành game cơ bản, có thể tự nâng cấp thêm:

- **Thêm chế độ chơi lại** - sau khi kết thúc, hỏi người chơi có muốn chơi lại không
- **Lưu điểm cao nhất** - ghi điểm cao nhất vào file `.txt`, đọc lại khi khởi động game
- **Thêm độ khó** - cho người chơi chọn dễ / thường / khó ở đầu game
- **Bảng xếp hạng** - lưu top 5 điểm cao nhất với tên người chơi
- **Thêm câu thoại** - viết thêm nhiều câu chữ để game cuốn hút hơn, có thể dùng list để quản lý
- **Tách dữ liệu ra dictionary** - lưu nội dung cửa ải, lời thoại vào dictionary thay vì viết trực tiếp trong code, giúp dễ sửa đổi mà không cần đụng logic

---

Chúc bạn học vui với **Khu Rừng Sói Đen**!
