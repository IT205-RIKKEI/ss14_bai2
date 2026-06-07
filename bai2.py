# Câu 1: Biến `total_points` được khai báo ở ngoài hàm nên đây là biến toàn cục (Global Variable). Biến toàn cục được tạo bên ngoài các hàm và có thể được truy cập từ nhiều nơi trong chương trình.

# Câu 2: Lỗi `UnboundLocalError: local variable 'total_points' referenced before assignment` xảy ra vì bên trong hàm có câu lệnh `total_points = total_points + points_earned`. Khi Python nhìn thấy phép gán cho `total_points`, nó tự động coi `total_points` trong hàm là một biến cục bộ (local variable). Tuy nhiên trước khi biến cục bộ này được gán giá trị, chương trình lại cố đọc giá trị của nó ở vế phải nên Python báo lỗi biến cục bộ được tham chiếu trước khi gán giá trị.

# Câu 3: Nếu chỉ đọc giá trị của `total_points` bên trong hàm, ví dụ `print(total_points)`, thì chương trình không bị lỗi. Python cho phép hàm đọc giá trị của biến toàn cục, chỉ phát sinh lỗi khi cố gắng thay đổi hoặc gán lại giá trị cho biến đó mà không khai báo đặc biệt.

# Câu 4: Từ khóa dùng để khai báo sử dụng và thay đổi biến toàn cục là `global`. Ví dụ:

# global total_points

# Khi đó Python sẽ hiểu rằng `total_points` trong hàm chính là biến toàn cục đã khai báo bên ngoài.

# Câu 5: Cách viết tốt hơn là không can thiệp trực tiếp vào biến toàn cục. Hàm nên nhận tổng điểm hiện tại và số điểm được thưởng làm tham số đầu vào, sau đó sử dụng lệnh `return` để trả về tổng điểm mới sau khi cộng. Cách này giúp chương trình dễ kiểm soát, dễ kiểm thử và hạn chế lỗi phát sinh từ biến toàn cục.

# Source code đúng theo Cách 2:
def add_reward_points(current_points, points_earned):
    print("Đã cộng thêm", points_earned, "điểm.")
    return current_points + points_earned
total_points = 100
total_points = add_reward_points(total_points, 50)
print("Tổng điểm hiện tại của khách hàng:", total_points)
