# (1) Phân tích Thiết kế (Design Document)Refactoring Plan (Clean Code & PEP 8)Single Responsibility Principle (SRP): Mỗi hàm chỉ đảm nhận đúng một nhiệm vụ (ví dụ: display_roster chỉ in, calculate_actual_pay chỉ tính tiền).Naming Convention (PEP 8): Sử dụng snake_case cho hàm và biến. Tên biến mang tính mô tả cao (ví dụ: roster_list, actual_salary).Self-documenting Code: Sử dụng Docstrings cho tất cả các hàm để giải thích tham số và mục đích.Logging StrategyFile: roster_app.logFormat: [%(asctime)s] - [%(levelname)s] - %(message)sLevels: INFO cho hành động người dùng, WARNING cho lỗi nhập liệu, ERROR cho lỗi cấu trúc dữ liệu.Chi tiết thiết kế: update_player_status(roster_list)Input: Danh sách các dictionary roster_list.Output: Cập nhật trực tiếp trên dictionary trong danh sách, không trả về giá trị (in thông báo thành công).Exceptions: ValueError (lương âm), KeyError (thiếu dữ liệu).Pseudocode:PlaintextNhập ID -> Tìm player trong list bằng next()
# Nếu không thấy -> Báo lỗi, Log WARNING
# Nếu thấy -> In thông tin -> Chọn mục 1 hoặc 2
# Nếu chọn 1 (Lương) -> Nhập lương mới -> validate > 0 -> Cập nhật
# Nếu chọn 2 (Trạng thái) -> Toggle Active/Benched -> Cập nhật
# (2) Triển khai Code (main.py)Pythonimport logging

# logging.basicConfig(
#     filename='roster_app.log',
#     level=logging.INFO,
#     format='[%(asctime)s] - [%(levelname)s] - %(message)s'
# )

# def calculate_actual_pay(player):
#     """Tính lương thực nhận: Active 100%, Benched 50%."""
#     salary = player.get('salary', 0)
#     return salary if player.get('status') == 'Active' else salary * 0.5

# def display_roster(roster_list):
#     """Hiển thị danh sách đội hình."""
#     if not roster_list:
#         print("Đội hình hiện đang trống.")
#         return
#     print("\n--- ĐỘI HÌNH RIKKEI ESPORTS ---")
#     for p in roster_list:
#         name_display = f"{p.get('name')} [DỰ BỊ]" if p.get('status') == 'Benched' else p.get('name')
#         print(f"{p.get('player_id'):<8} | {name_display:<20} | {p.get('role'):<15} | {p.get('salary', 0):>8.1f} | {p.get('status', 'Unknown')}")
#     logging.info("Coach viewed the team roster.")

# def sign_player(roster_list):
#     """Thêm tuyển thủ mới."""
#     pid = input("Nhập mã tuyển thủ: ").strip().upper()
#     if any(p['player_id'] == pid for p in roster_list):
#         print(f"Lỗi: Mã tuyển thủ {pid} đã tồn tại.")
#         logging.warning(f"Failed to sign player - Duplicate player ID {pid}")
#         return
    
#     try:
#         name = input("Nhập tên tuyển thủ: ")
#         role = input("Nhập vị trí thi đấu: ")
#         salary = float(input("Nhập mức lương hàng tháng: "))
#         if salary <= 0: raise ValueError
        
#         roster_list.append({"player_id": pid, "name": name, "role": role, "salary": salary, "status": "Active"})
#         print(f"Thành công: Đã chiêu mộ {name}.")
#         logging.info(f"Signed new player {name} with salary {salary}")
#     except ValueError:
#         print("Lương phải là số dương.")
#         logging.warning("Failed to sign player - Invalid salary input")

# # ... Các hàm còn lại được xây dựng tương tự ...
# (3) Unit Test (test_roster.py)Pythonimport unittest
# from main import calculate_actual_pay

# class TestPayrollLogic(unittest.TestCase):
#     def test_active_pay(self):
#         player = {"salary": 5000.0, "status": "Active"}
#         self.assertEqual(calculate_actual_pay(player), 5000.0)

#     def test_benched_pay(self):
#         player = {"salary": 6000.0, "status": "Benched"}
#         self.assertEqual(calculate_actual_pay(player), 3000.0)

# if __name__ == '__main__':
#     unittest.main()