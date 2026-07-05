# Hướng dẫn tự viết Game 1 từ đầu đến cuối

## Giới thiệu

File này hướng dẫn bạn tự viết lại game **Khu Rừng Sói Đen - Game đoán số** hoàn toàn từ đầu. Mỗi bước đều có giải thích chi tiết, giúp bạn hiểu **tại sao** cần viết như vậy, không chỉ copy-paste thụ động.

Bạn sẽ viết tất cả trong một file Python duy nhất: `game1_soi_den_doan_so.py`.

---

## Bước 1: Tạo file Python mới

Mở thư mục dự án, tạo một file mới tên `game1_soi_den_doan_so.py`.

Trên Windows dùng terminal, có thể dùng:

```bash
cd "D:\FPTU_SUPPORT\CODEFIT\codefit-game\codefit-game-1"
type nul > game1_soi_den_doan_so.py
```

Hoặc đơn giản hơn: mở thư mục trong File Explorer, tạo file mới bằng Notepad hoặc VS Code, rồi lưu với tên đó.

Mở file bằng trình soạn thảo code (VS Code khuyến khích vì có syntax highlighting).

---

## Bước 2: Import thư viện random

Ở dòng đầu tiên của file, viết:

```python
import random
```

### Giải thích

`random` là thư viện chuẩn của Python - có sẵn khi cài Python, không cần cài thêm. Thư viện này cung cấp hàm `randint(a, b)` để sinh một số nguyên ngẫu nhiên trong khoảng từ `a` đến `b` (bao gồm cả a và b).

Ví dụ: `random.randint(1, 10)` trả về một số ngẫu nhiên từ 1, 2, 3, ..., 10.

Game cần sinh số bí mật mỗi khi bắt đầu một cửa ải, nên cần `random`.

---

## Bước 3: Viết hàm ask_int

Viết đoạn code sau vào file (sau dòng import):

```python
def ask_int(prompt, min_value=None, max_value=None):
    """Ask until the player enters a valid integer in range."""
    while True:
        raw = input(prompt).strip()

        if raw.lower() in {"q", "quit", "thoat", "exit"}:
            return None

        try:
            number = int(raw)
        except ValueError:
            print("Vui lòng nhập một số nguyên, hoặc nhập q để thoát.")
            continue

        if min_value is not None and number < min_value:
            print(f"Số phải >= {min_value}.")
            continue

        if max_value is not None and number > max_value:
            print(f"Số phải <= {max_value}.")
            continue

        return number
```

### Giải thích từng phần

**Dòng 1**: `def ask_int(prompt, min_value=None, max_value=None):`

- `def` là từ khóa để khai báo một hàm mới trong Python
- `ask_int` là tên hàm (đặt tên gợi nhớ: hàm hỏi một số nguyên)
- `prompt` là tham số bắt buộc: chuỗi câu hỏi để hiển thị cho người chơi
- `min_value` và `max_value` là tham số tùy chọn: giới hạn dưới và trên của số được phép nhập. Mặc định là `None`, nghĩa là không giới hạn.

**Dòng 2**: `"""Ask until the player enters a valid integer in range."""`

- Đây là docstring - chuỗi mô tả hàm. Không ảnh hưởng logic, chỉ giúp người đọc code hiểu hàm làm gì.

**Dòng 3**: `while True:`

- Vòng lặp vô hạn. Hàm sẽ hỏi đi hỏi lại cho đến khi người dùng nhập đúng dữ liệu hợp lệ.

**Dòng 4**: `raw = input(prompt).strip()`

- `input(prompt)` hiển thị câu hỏi và chờ người dùng gõ Enter
- `.strip()` là phương thức của chuỗi, loại bỏ khoảng trắng thừa ở đầu và cuối chuỗi
- Ví dụ: nếu người dùng gõ `  17  `, `.strip()` sẽ trả về `17`
- Kết quả được lưu vào biến `raw` (chuỗi thô, chưa xử lý)

**Dòng 5-6**:

```python
if raw.lower() in {"q", "quit", "thoat", "exit"}:
    return None
```

- `raw.lower()` chuyển chuỗi thành chữ thường, để nhận cả "Q", "q", "Quit", "QUIT"...
- Kiểm tra xem chuỗi có nằm trong tập hợp `{"q", "quit", "thoat", "exit"}` không
- Nếu đúng, hàm trả về `None` (không phải số) để báo người chơi muốn thoát

**Dòng 7-9**:

```python
try:
    number = int(raw)
except ValueError:
    print("Vui lòng nhập một số nguyên, hoặc nhập q để thoát.")
    continue
```

- `int(raw)` cố gắng chuyển chuỗi thành số nguyên
- Nếu người dùng gõ `abc`, `int("abc")` sẽ gây lỗi `ValueError`
- `try/except` bắt lỗi đó: nếu có lỗi thì in thông báo và quay lại vòng lặp (`continue`), không crash chương trình
- Nếu chuyển thành công thì `number` giờ là một số nguyên

**Dòng 10-11**:

```python
if min_value is not None and number < min_value:
    print(f"Số phải >= {min_value}.")
    continue
```

- Kiểm tra nếu có giới hạn dưới (`min_value`) VÀ số nhập vào nhỏ hơn giới hạn đó
- Nếu đúng, in thông báo và quay lại nhập lại
- `f"..."` là f-string: cách viết chuỗi có chèn biến trong Python 3.6+

**Dòng 12-13**:

```python
if max_value is not None and number > max_value:
    print(f"Số phải <= {max_value}.")
    continue
```

- Tương tự: kiểm tra giới hạn trên, nếu số lớn hơn thì báo lỗi và nhập lại

**Dòng 14**: `return number`

- Tất cả kiểm tra đều qua → trả về số nguyên hợp lệ

---

## Bước 4: Viết hàm play_round(level)

Viết tiếp vào file:

```python
def play_round(level):
    max_number = 20 + level * 10
    secret = random.randint(1, max_number)
    attempts = 7

    print("\n=== Cửa Ải", level, ": Sói Đen Giữ Cổng ===")
    print(f"Sói Đen đã giấu một con số từ 1 đến {max_number}.")
    print(f"Bạn có {attempts} lượt đoán. Nhập q để thoát.")

    for turn in range(1, attempts + 1):
        guess = ask_int(f"Lượt {turn}/{attempts} - Dự đoán của bạn: ", 1, max_number)

        if guess is None:
            print("Bạn rời khỏi khu rừng. Hẹn gặp lại!")
            return False

        if guess == secret:
            print("Chính xác! Sói Đen cúi đầu nhường đường.")
            return True

        if guess < secret:
            print("Số bí mật lớn hơn.")
        else:
            print("Số bí mật nhỏ hơn.")

    print(f"Bạn đã hết lượt. Số bí mật là {secret}.")
    return False
```

### Giải thích từng phần

**Dòng 1**: `def play_round(level):`

- Hàm nhận tham số `level` - số thứ tự cửa ải (1, 2, hoặc 3)
- Mỗi lần gọi hàm này là một lần chơi một level

**Dòng 2**: `max_number = 20 + level * 10`

- Công thức tính giới hạn trên của số bí mật theo level
- Level 1: max = 20 + 1 * 10 = **30**
- Level 2: max = 20 + 2 * 10 = **40**
- Level 3: max = 20 + 3 * 10 = **50**
- Công thức này giúp mỗi level tự động có khoảng lớn hơn, không cần viết if/elif

**Dòng 3**: `secret = random.randint(1, max_number)`

- Sinh số bí mật ngẫu nhiên trong khoảng từ 1 đến max_number (bao gồm cả 2 đầu)
- Số này được giấu đi, người chơi phải đoán

**Dòng 4**: `attempts = 7`

- Mỗi level cho 7 lượt đoán. Hết 7 lượt mà chưa đoán đúng thì thua.

**Dòng 5-7**: In tiêu đề cửa ải và hướng dẫn cho người chơi

**Dòng 8**: `for turn in range(1, attempts + 1):`

- `range(1, attempts + 1)` tạo dãy số: 1, 2, 3, 4, 5, 6, 7
- Vòng lặp chạy đúng 7 lần (7 lượt đoán)
- `range(1, 8)` trong Python không bao gồm số 8, nên cần `attempts + 1`
- Biến `turn` tăng dần từ 1 đến 7, dùng để hiển thị "Lượt X/7"

**Dòng 9**: `guess = ask_int(f"Lượt {turn}/{attempts} - Dự đoán của bạn: ", 1, max_number)`

- Gọi hàm `ask_int` đã viết ở Bước 3
- Hiển thị: "Lượt 1/7 - Dự đoán của bạn: "
- Yêu cầu nhập số từ 1 đến max_number
- Trả về số người chơi nhập, hoặc `None` nếu nhập q

**Dòng 10-11**:

```python
if guess is None:
    print("Bạn rời khỏi khu rừng. Hẹn gặp lại!")
    return False
```

- Nếu `ask_int` trả về `None` (người chơi gõ q), thoát hàm và trả về `False`
- `False` nghĩa là cửa ải này không thắng

**Dòng 12-13**:

```python
if guess == secret:
    print("Chính xác! Sói Đen cúi đầu nhường đường.")
    return True
```

- Nếu số đoán bằng số bí mật → thắng cửa ải, trả về `True`

**Dòng 14-17**:

```python
if guess < secret:
    print("Số bí mật lớn hơn.")
else:
    print("Số bí mật nhỏ hơn.")
```

- Nếu số đoán nhỏ hơn secret → báo bí mật lớn hơn
- Ngược lại (số đoán lớn hơn secret) → báo bí mật nhỏ hơn
- Không cần thêm điều kiện `guess > secret` vì đã loại trường hợp bằng `if` trước đó

**Dòng 18-19**: Kết thúc vòng lặp mà chưa return True

```python
print(f"Bạn đã hết lượt. Số bí mật là {secret}.")
return False
```

- Hết 7 lượt → in số bí mật và trả về `False`

---

## Bước 5: Viết hàm main()

Viết tiếp vào file:

```python
def main():
    print("HỌC VIỆN CODEFIT - CHƯƠNG 1: KHU RỪNG SÓI ĐEN")
    print("Nhiệm vụ: đoán đúng mật số để lấy Mảnh Bản Đồ đầu tiên.")

    name = input("Tên học viên của bạn: ").strip() or "CodeFitter"
    print(f"Chào {name}! Hành trình Python bắt đầu.")

    score = 0

    for level in range(1, 4):
        if play_round(level):
            score += 10
        else:
            break

    print("\n=== KẾT QUẢ ===")
    print(f"Điểm của {name}: {score}")

    if score == 30:
        print("Bạn nhận được Mảnh Bản Đồ 1: biểu tượng Vòng Lặp.")
        print("Gợi ý chương sau: muốn mở cổng thư viện, hãy trả lời câu hỏi của Cú Già.")
    else:
        print("Bạn cần luyện thêm điều kiện if và vòng lặp for để vượt qua khu rừng.")
```

### Giải thích từng phần

**Dòng 1**: `def main():`

- Hàm `main()` là điểm bắt đầu chính của chương trình, nơi điều phối toàn bộ game

**Dòng 2-3**: In cốt truyện mở đầu

**Dòng 4**: `name = input("Tên học viên của bạn: ").strip() or "CodeFitter"`

- Nhận tên người chơi
- `.strip()` loại bỏ khoảng trắng thừa
- `or "CodeFitter"`: nếu người chơi không nhập gì (chuỗi rỗng), dùng tên mặc định "CodeFitter"
- Trong Python, chuỗi rỗng `""` được coi là `False`, nên `"" or "CodeFitter"` trả về `"CodeFitter"`

**Dòng 5**: In lời chào với tên người chơi

**Dòng 6**: `score = 0`

- Khởi tạo biến điểm bắt đầu từ 0

**Dòng 7-10**: Vòng lặp 3 level

```python
for level in range(1, 4):
    if play_round(level):
        score += 10
    else:
        break
```

- `range(1, 4)` tạo dãy: 1, 2, 3
- Gọi `play_round(level)` để chơi từng cửa ải
- Nếu thắng (`True`) → cộng 10 điểm, tiếp tục level tiếp theo
- Nếu thua (`False`) → `break` dừng vòng lặp, không chơi tiếp

**Dòng 11-19**: In kết quả cuối game

- Nếu `score == 30` (thắng đủ 3 level) → in thông báo nhận Mảnh Bản Đồ 1 và gợi ý sang game tiếp theo
- Nếu không → in thông báo động viên

---

## Bước 6: Thêm điểm bắt đầu chương trình

Viết dòng cuối cùng vào file:

```python
if __name__ == "__main__":
    main()
```

### Giải thích

- `if __name__ == "__main__":` là một cú pháp đặc biệt trong Python
- Khi file được **chạy trực tiếp** (ví dụ: `python game1_soi_den_doan_so.py`), Python tự động gán `__name__ = "__main__"`, nên điều kiện này đúng và `main()` được gọi
- Khi file được **import** vào một script khác (ví dụ: `import game1_soi_den_doan_so`), Python gán `__name__ = "game1_soi_den_doan_so"`, nên `main()` không chạy, tránh chạy game khi chỉ muốn dùng hàm
- **Luôn luôn** viết dòng này khi tạo chương trình Python độc lập

---

## Bước 7: Ghép code hoàn chỉnh

Toàn bộ code cuối cùng (sau khi ghép đúng thứ tự):

```python
import random


def ask_int(prompt, min_value=None, max_value=None):
    """Ask until the player enters a valid integer in range."""
    while True:
        raw = input(prompt).strip()

        if raw.lower() in {"q", "quit", "thoat", "exit"}:
            return None

        try:
            number = int(raw)
        except ValueError:
            print("Vui lòng nhập một số nguyên, hoặc nhập q để thoát.")
            continue

        if min_value is not None and number < min_value:
            print(f"Số phải >= {min_value}.")
            continue

        if max_value is not None and number > max_value:
            print(f"Số phải <= {max_value}.")
            continue

        return number


def play_round(level):
    max_number = 20 + level * 10
    secret = random.randint(1, max_number)
    attempts = 7

    print("\n=== Cửa Ải", level, ": Sói Đen Giữ Cổng ===")
    print(f"Sói Đen đã giấu một con số từ 1 đến {max_number}.")
    print(f"Bạn có {attempts} lượt đoán. Nhập q để thoát.")

    for turn in range(1, attempts + 1):
        guess = ask_int(f"Lượt {turn}/{attempts} - Dự đoán của bạn: ", 1, max_number)

        if guess is None:
            print("Bạn rời khỏi khu rừng. Hẹn gặp lại!")
            return False

        if guess == secret:
            print("Chính xác! Sói Đen cúi đầu nhường đường.")
            return True

        if guess < secret:
            print("Số bí mật lớn hơn.")
        else:
            print("Số bí mật nhỏ hơn.")

    print(f"Bạn đã hết lượt. Số bí mật là {secret}.")
    return False


def main():
    print("HỌC VIỆN CODEFIT - CHƯƠNG 1: KHU RỪNG SÓI ĐEN")
    print("Nhiệm vụ: đoán đúng mật số để lấy Mảnh Bản Đồ đầu tiên.")

    name = input("Tên học viên của bạn: ").strip() or "CodeFitter"
    print(f"Chào {name}! Hành trình Python bắt đầu.")

    score = 0

    for level in range(1, 4):
        if play_round(level):
            score += 10
        else:
            break

    print("\n=== KẾT QUẢ ===")
    print(f"Điểm của {name}: {score}")

    if score == 30:
        print("Bạn nhận được Mảnh Bản Đồ 1: biểu tượng Vòng Lặp.")
        print("Gợi ý chương sau: muốn mở cổng thư viện, hãy trả lời câu hỏi của Cú Già.")
    else:
        print("Bạn cần luyện thêm điều kiện if và vòng lặp for để vượt qua khu rừng.")


if __name__ == "__main__":
    main()
```

---

## Bước 8: Chạy game

### Trên Windows PowerShell hoặc CMD

Đi vào thư mục dự án:

```bash
cd "D:\FPTU_SUPPORT\CODEFIT\codefit-game\codefit-game-1"
```

Chạy game:

```bash
python game1_soi_den_doan_so.py
```

Hoặc nếu máy cần dùng `python3`:

```bash
python3 game1_soi_den_doan_so.py
```

Nếu thấy dòng chào `HỌC VIỆN CODEFIT - CHƯƠNG 1: KHU RỪNG SÓI ĐEN` thì game chạy thành công.

---

## Bước 9: Test game

Sau khi viết xong, hãy tự test theo các trường hợp sau:

### Test 1: Chạy bình thường

Nhập tên bất kỳ (ví dụ: "Minh"), nhập số hợp lệ trong khoảng cho phép.

Kết quả mong muốn: game chạy bình thường, không crash.

### Test 2: Nhập chữ thay vì số

Khi game yêu cầu nhập số, gõ `abc` rồi Enter.

Kết quả mong muốn:
```
Vui lòng nhập một số nguyên, hoặc nhập q để thoát.
```

### Test 3: Nhập số nhỏ hơn giới hạn

Khi game yêu cầu nhập số, gõ `-1` rồi Enter.

Kết quả mong muốn:
```
Số phải >= 1.
```

### Test 4: Nhập số lớn hơn giới hạn

Khi game yêu cầu nhập số, gõ `999` rồi Enter.

Kết quả mong muốn (level 1):
```
Số phải <= 30.
```

### Test 5: Thoát bằng q

Khi game yêu cầu nhập số, gõ `q` rồi Enter.

Kết quả mong muốn:
```
Bạn rời khỏi khu rừng. Hẹn gặp lại!
=== KẾT QUẢ ===
Điểm của [tên]: [số điểm]
```

### Test 6: Luồng thắng (test nhanh bằng debug)

Thêm dòng `print("DEBUG secret =", secret)` sau dòng `secret = random.randint(1, max_number)` trong hàm `play_round()`. Chạy game, nhìn số bí mật, nhập đúng số đó. Lặp lại cho 3 level. Điểm cuối phải là 30. Sau đó xóa dòng debug.

### Test 7: Luồng thua

Nhập sai liên tục 7 lượt (số từ 1 đến max_number nhưng luôn sai). Game phải báo hết lượt, hiện số bí mật, và kết thúc an toàn.

---

## Tổng kết

Qua 9 bước trên, bạn đã tự viết hoàn chỉnh một game Python terminal từ đầu. Các khái niệm đã học:

- `print()` và `input()`
- Biến và kiểu `int`
- `if / else`
- Vòng lặp `for`
- `try / except`
- Thư viện `random`
- Hàm (function)
- `if __name__ == "__main__":`
