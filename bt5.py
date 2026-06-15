import logging
from typing import List, Dict, Optional

# Cấu hình logging
logging.basicConfig(
    filename='fantasy_league.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

def find_player_by_id(players: List[Dict], player_id: str) -> Optional[int]:
    """Tìm index của tuyển thủ theo ID (chuẩn hóa đầu vào)."""
    pid = player_id.strip().upper()
    for index, player in enumerate(players):
        if player.get("player_id", "").upper() == pid:
            return index
    return None

def display_market(players: List[Dict]) -> None:
    """Hiển thị sàn giao dịch."""
    if not players:
        print("Sàn giao dịch hiện chưa có tuyển thủ nào.")
        return

    print("\n--- SÀN GIAO DỊCH TUYỂN THỦ ---")
    print(f"{'ID':<6} | {'Tên':<10} | {'Giá':<6} | {'Token':<6} | {'Điểm':<5} | {'Hệ số':<5} | {'Trạng thái'}")
    print("-" * 80)
    for p in players:
        tokens = p.get("fan_tokens", 0)
        status = "Chưa có người đầu tư"
        if 0 < tokens <= 1000: status = "Đang thu hút"
        elif tokens > 1000: status = "Tuyển thủ Hot"
        
        print(f"{p.get('player_id', 'T999'):<6} | {p.get('name', 'Unknown'):<10} | "
              f"{p.get('market_value', 0):<6} | {tokens:<6} | "
              f"{p.get('match_points', 0):<5} | {p.get('form_multiplier', 1.0):<5} | {status}")
    logging.info("User viewed the player market.")

def invest_tokens(players: List[Dict]) -> None:
    """Đầu tư fan token vào tuyển thủ."""
    pid = input("Nhập mã tuyển thủ: ")
    idx = find_player_by_id(players, pid)
    
    if idx is None:
        print("Không tìm thấy tuyển thủ!")
        logging.warning(f"Invest failed - Player {pid.upper()} not found")
        return

    try:
        amount = int(input("Nhập số token muốn đầu tư: "))
        if amount <= 0: raise ValueError
        players[idx]["fan_tokens"] += amount
        print(f"Thành công: Đã đầu tư {amount} token vào {players[idx]['name']}.")
        logging.info(f"Invested {amount} tokens into {players[idx]['player_id']}")
    except ValueError:
        print("Số token phải là số nguyên dương. Vui lòng nhập lại.")
        logging.warning("Invalid token input while investing")

def withdraw_tokens(players: List[Dict]) -> None:
    """Rút vốn fan token với phí 10%."""
    pid = input("Nhập mã tuyển thủ: ")
    idx = find_player_by_id(players, pid)
    
    if idx is None:
        print("Không tìm thấy tuyển thủ!")
        return

    try:
        amount = int(input("Nhập số token muốn rút: "))
        if amount > players[idx]["fan_tokens"]:
            print("Không thể rút. Số token muốn rút vượt quá số Fan Token hiện có.")
            logging.warning("Withdraw failed - Amount exceeds current fan tokens")
            return
        
        fee = amount * 0.1
        actual_received = amount - fee
        players[idx]["fan_tokens"] -= amount
        print(f"Thành công: Đã rút {amount} token. Phí: {fee}, Thực nhận: {actual_received}")
        logging.info(f"Withdrawn {amount} tokens from {players[idx]['player_id']}. Actual received: {actual_received}")
    except ValueError:
        print("Số token không hợp lệ.")

def update_form(players: List[Dict]) -> None:
    """Cập nhật hệ số phong độ (0.5 - 2.5)."""
    pid = input("Nhập mã tuyển thủ: ")
    idx = find_player_by_id(players, pid)
    
    if idx is None: return

    try:
        new_multiplier = float(input("Nhập hệ số phong độ mới (0.5 - 2.5): "))
        if not (0.5 <= new_multiplier <= 2.5):
            print("Hệ số phong độ chỉ được nằm trong khoảng 0.5 đến 2.5.")
            return
        players[idx]["form_multiplier"] = new_multiplier
        logging.info(f"Updated form multiplier for {players[idx]['player_id']} to {new_multiplier}")
    except ValueError:
        print("Hệ số phong độ phải là số thực.")

# ... (Hàm main điều khiển menu)
# 2. Unit Test (test_fantasy.py)
# Việc viết Unit Test giúp đảm bảo các logic toán học về phí giao dịch luôn chính xác.


import unittest

def calc_actual_withdrawal(amount: int) -> float:
    if amount < 0: raise ValueError("Amount cannot be negative")
    return amount * 0.9

class TestFantasyLogic(unittest.TestCase):
    def test_withdrawal_calculation_valid(self):
        self.assertEqual(calc_actual_withdrawal(100), 90.0)

    def test_withdrawal_calculation_negative(self):
        with self.assertRaises(ValueError):
            calc_actual_withdrawal(-50)

if __name__ == '__main__':
    unittest.main()