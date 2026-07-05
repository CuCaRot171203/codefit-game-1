"""
Khu Rừng Sói Đen - Game đoán số
Chương 1 trong chuỗi CodeFit Quest.
Chạy bằng terminal, không dùng thư viện ngoài.
Python 3.10+
"""

import random


# =============================================================================
# Hàm ask_int: nhập số nguyên an toàn từ người chơi
# =============================================================================
# Mục đích:
#   - Hiển thị câu hỏi (prompt) cho người chơi
#   - Chờ người chơi nhập giá trị
#   - Kiểm tra giá trị nhập vào:
#       + Nếu nhập q/quit/exit/thoat -> trả về None (thoát game)
#       + Nếu nhập chữ thay vì số -> báo lỗi, hỏi lại
#       + Nếu nhập số nhỏ hơn min_value -> báo lỗi, hỏi lại
#       + Nếu nhập số lớn hơn max_value -> báo lỗi, hỏi lại
#       + Nếu hợp lệ -> trả về số nguyên
# Tham số:
#   - prompt: câu hỏi hiển thị cho người chơi
#   - min_value: giới hạn dưới (mặc định None = không giới hạn)
#   - max_value: giới hạn trên (mặc định None = không giới hạn)
# Trả về:
#   - Số nguyên hợp lệ nếu người chơi nhập đúng
#   - None nếu người chơi muốn thoát
# =============================================================================
def ask_int(prompt, min_value=None, max_value=None):
    while True:
        # Nhận dữ liệu từ người chơi, loại bỏ khoảng trắng thừa đầu/cuối
        raw = input(prompt).strip()

        # Kiểm tra người chơi có muốn thoát không
        # .lower() chuyển thành chữ thường để nhận cả "Q", "q", "Quit"...
        # Kiểm tra xem có nằm trong tập {"q", "quit", "exit", "thoat"} không
        if raw.lower() in {"q", "quit", "thoat", "exit"}:
            return None

        # Thử chuyển chuỗi thành số nguyên
        try:
            number = int(raw)
        except ValueError:
            # Nếu chuyển thất bại (người chơi nhập chữ, ký tự đặc biệt...)
            # thì báo lỗi và quay lại vòng lặp để hỏi lại
            print("Vui lòng nhập một số nguyên, hoặc nhập q để thoát.")
            continue

        # Kiểm tra số nhập vào có nhỏ hơn giới hạn dưới không
        # Ví dụ: nếu min_value = 1 mà người chơi nhập -1 hoặc 0
        # thì báo lỗi và yêu cầu nhập lại
        if min_value is not None and number < min_value:
            print(f"Số phải >= {min_value}.")
            continue

        # Kiểm tra số nhập vào có lớn hơn giới hạn trên không
        # Ví dụ: nếu max_value = 30 mà người chơi nhập 999
        # thì báo lỗi và yêu cầu nhập lại
        if max_value is not None and number > max_value:
            print(f"Số phải <= {max_value}.")
            continue

        # Tất cả kiểm tra đều qua -> trả về số nguyên hợp lệ
        return number


# =============================================================================
# Hàm play_round: xử lý một cửa ải (một level chơi)
# =============================================================================
# Mục đích:
#   - Tạo một số bí mật ngẫu nhiên cho cửa ải hiện tại
#   - Cho người chơi 7 lượt đoán số
#   - Mỗi lượt: nhận dự đoán, so sánh với số bí mật, phản hồi
#   - Thắng nếu đoán đúng trong 7 lượt
#   - Thua nếu hết 7 lượt mà chưa đoán đúng
# Tham số:
#   - level: số thứ tự cửa ải (1, 2 hoặc 3)
#       + Level 1: số từ 1 đến 30
#       + Level 2: số từ 1 đến 40
#       + Level 3: số từ 1 đến 50
# Trả về:
#   - True nếu người chơi đoán đúng (thắng cửa ải)
#   - False nếu người chơi hết lượt hoặc thoát giữa chừng
# =============================================================================
def play_round(level):
    # Tính giới hạn trên của số bí mật dựa vào level
    # Công thức: max = 20 + level * 10
    # -> Level 1: max = 30, Level 2: max = 40, Level 3: max = 50
    max_number = 20 + level * 10

    # Sinh số bí mật ngẫu nhiên từ 1 đến max_number (bao gồm cả 2 đầu)
    secret = random.randint(1, max_number)

    # Mỗi cửa ải cho 7 lượt đoán
    attempts = 7

    # In tiêu đề cửa ải để người chơi biết đang ở level nào
    print("\n=== Cửa Ải", level, ": Sói Đen Giữ Cổng ===")
    print(f"Sói Đen đã giấu một con số từ 1 đến {max_number}.")
    print(f"Bạn có {attempts} lượt đoán. Nhập q để thoát.")

    # Vòng lặp for: chạy đúng 7 lượt đoán
    # range(1, attempts + 1) tạo dãy: 1, 2, 3, 4, 5, 6, 7
    # +1 vì range không bao gồm số cuối
    for turn in range(1, attempts + 1):
        # Gọi hàm ask_int để nhận dự đoán từ người chơi
        # Yêu cầu nhập số từ 1 đến max_number
        guess = ask_int(f"Lượt {turn}/{attempts} - Dự đoán của bạn: ", 1, max_number)

        # Kiểm tra người chơi có thoát giữa chừng không
        # ask_int trả về None khi người chơi nhập q/quit/exit/thoat
        if guess is None:
            print("Bạn rời khỏi khu rừng. Hẹn gặp lại!")
            return False

        # Kiểm tra dự đoán có bằng số bí mật không
        # Nếu đúng -> thắng cửa ải, trả về True để cộng điểm
        if guess == secret:
            print("Chính xác! Sói Đen cúi đầu nhường đường.")
            return True

        # Dự đoán không đúng -> so sánh để đưa ra gợi ý
        # Nếu dự đoán nhỏ hơn số bí mật -> bí mật lớn hơn
        if guess < secret:
            print("Số bí mật lớn hơn.")
        else:
            # Trường hợp còn lại: dự đoán lớn hơn số bí mật
            # -> bí mật nhỏ hơn
            print("Số bí mật nhỏ hơn.")

    # Hết 7 lượt mà chưa đoán đúng -> thua cửa ải này
    print(f"Bạn đã hết lượt. Số bí mật là {secret}.")
    return False


# =============================================================================
# Hàm main: điều phối toàn bộ game
# =============================================================================
# Mục đích:
#   - In cốt truyện mở đầu game
#   - Nhận tên người chơi
#   - Chạy lần lượt 3 cửa ải (level 1, 2, 3)
#   - Tính điểm: mỗi cửa ải thắng được +10 điểm
#   - In kết quả cuối game và thông báo tương ứng
# Trả về: Không có (None)
# =============================================================================
def main():
    # In tiêu đề và cốt truyện mở đầu
    print("HỌC VIỆN CODEFIT - CHƯƠNG 1: KHU RỪNG SÓI ĐEN")
    print("Nhiệm vụ: đoán đúng mật số để lấy Mảnh Bản Đồ đầu tiên.")

    # Nhận tên người chơi
    # .strip() loại bỏ khoảng trắng thừa đầu/cuối
    # or "CodeFitter": nếu người chơi không nhập gì (chuỗi rỗng)
    # thì dùng tên mặc định "CodeFitter"
    # (trong Python, chuỗi rỗng "" được coi là False, nên "" or x = x)
    name = input("Tên học viên của bạn: ").strip() or "CodeFitter"
    print(f"Chào {name}! Hành trình Python bắt đầu.")

    # Khởi tạo điểm bắt đầu từ 0
    # Mỗi level thắng được +10 điểm, thắng đủ 3 level = 30 điểm
    score = 0

    # Vòng lặp for: chơi lần lượt 3 cửa ải
    # range(1, 4) tạo dãy: 1, 2, 3
    for level in range(1, 4):
        # Gọi hàm play_round để chơi cửa ải hiện tại
        # Nếu thắng (play_round trả về True) -> cộng 10 điểm
        if play_round(level):
            score += 10
        else:
            # Nếu thua (play_round trả về False)
            # -> dừng vòng lặp, không chơi tiếp các level sau
            break

    # In kết quả cuối game
    print("\n=== KẾT QUẢ ===")
    print(f"Điểm của {name}: {score}")

    # Kiểm tra điểm để hiển thị thông báo tương ứng
    # Nếu score == 30 (thắng đủ 3 level) -> nhận Mảnh Bản Đồ 1
    if score == 30:
        print("Bạn nhận được Mảnh Bản Đồ 1: biểu tượng Vòng Lặp.")
        print("Gợi ý chương sau: muốn mở cổng thư viện, hãy trả lời câu hỏi của Cú Già.")
    else:
        # score < 30: thua ở một cửa ải nào đó
        print("Bạn cần luyện thêm điều kiện if và vòng lặp for để vượt qua khu rừng.")


# =============================================================================
# Điểm bắt đầu chương trình
# =============================================================================
# if __name__ == "__main__": là cú pháp đặc biệt trong Python
# Khi file được chạy trực tiếp (python game1_soi_den_doan_so.py):
#   -> Python tự động gán __name__ = "__main__"
#   -> Điều kiện đúng -> gọi main() để khởi động game
# Khi file được import vào script khác (import game1_soi_den_doan_so):
#   -> Python gán __name__ = "game1_soi_den_doan_so"
#   -> Điều kiện sai -> main() không chạy, tránh chạy game khi chỉ muốn dùng hàm
# Luôn luôn đặt ở cuối file, sau tất cả định nghĩa hàm
# =============================================================================
if __name__ == "__main__":
    main()
