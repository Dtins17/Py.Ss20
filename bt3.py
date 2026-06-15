import logging
import sys

# Cấu hình logging
logging.basicConfig(
    filename='tournament_app.log',
    level=logging.INFO,
    format='[%(asctime)s] - [%(levelname)s] - %(message)s'
)

def display_matches(match_list):
    """Hiển thị danh sách trận đấu."""
    if not match_list:
        print("Hiện chưa có trận đấu nào trong hệ thống.")
        return

    print("\n--- LỊCH THI ĐẤU & KẾT QUẢ ---")
    print(f"{'Mã trận':<10} | {'Đội A':<15} | {'Đội B':<15} | {'Tỷ số':<7} | {'Trạng thái'}")
    print("-" * 70)
    for m in match_list:
        print(f"{m['match_id']:<10} | {m['team_a']:<15} | {m['team_b']:<15} | "
              f"{m['score_a']}-{m['score_b']:<5} | {m['status']}")
    
    logging.info("User viewed the match list.")

def add_match(match_list):
    """Thêm trận đấu mới vào hệ thống."""
    print("\n--- THÊM TRẬN ĐẤU MỚI ---")
    m_id = input("Nhập mã trận đấu: ").strip()
    if not m_id:
        print("Mã trận đấu không được để trống.")
        logging.warning("User tried to add a match with empty match ID.")
        return

    if any(m['match_id'] == m_id for m in match_list):
        print(f"Lỗi: Mã trận đấu {m_id} đã tồn tại.")
        logging.warning(f"Match ID {m_id} already exists.")
        return

    team_a = input("Nhập tên Đội A: ").strip()
    team_b = input("Nhập tên Đội B: ").strip()
    
    if not team_a or not team_b:
        print("Tên đội không được để trống.")
        logging.warning("User tried to add a match with empty team name.")
        return

    new_match = {"match_id": m_id, "team_a": team_a, "team_b": team_b, 
                 "score_a": 0, "score_b": 0, "status": "Pending"}
    match_list.append(new_match)
    print(f"Thành công: Đã thêm trận đấu {m_id}.")
    logging.info(f"Match {m_id} added successfully")

def update_score(match_list):
    """Cập nhật tỷ số trận đấu với cơ chế bẫy lỗi nhập liệu."""
    m_id = input("Nhập mã trận đấu cần cập nhật: ").strip()
    match = next((m for m in match_list if m['match_id'] == m_id), None)
    
    if not match:
        print(f"Không tìm thấy trận đấu mang mã {m_id}.")
        logging.warning(f"User tried to update non-existing match {m_id}")
        return

    print(f"\nTrận đấu: {match['team_a']} vs {match['team_b']} ({match['status']})")
    
    try:
        s_a = int(input("Nhập điểm Đội A: "))
        s_b = int(input("Nhập điểm Đội B: "))
        if s_a < 0 or s_b < 0:
            raise ValueError("Negative score")
        
        if s_a == 0 and s_b == 0:
            confirm = input("Tỷ số đang là 0-0. Trọng tài có xác nhận hoàn thành không? (y/n): ")
            status = "Completed" if confirm.lower() == 'y' else "Pending"
        else:
            status = "Completed"
            
        match.update({"score_a": s_a, "score_b": s_b, "status": status})
        print(f"Thành công: Đã cập nhật tỷ số trận đấu {m_id}.")
        logging.info(f"Match {m_id} score updated successfully")
        
    except ValueError as e:
        error_msg = f"Invalid score input. Error: {str(e)}"
        print("Điểm số không hợp lệ. Vui lòng nhập số nguyên >= 0.")
        logging.error(error_msg)

def determine_winner(match):
    """Xác định đội thắng cuộc."""
    if match.get("status") != "Completed":
        return "Not Started"
    if match["score_a"] > match["score_b"]:
        return match["team_a"]
    elif match["score_a"] < match["score_b"]:
        return match["team_b"]
    return "Draw"

def generate_report(match_list):
    """Báo cáo thống kê giải đấu."""
    completed = [m for m in match_list if m['status'] == "Completed"]
    if not completed:
        print("Chưa có trận đấu nào hoàn thành.")
    else:
        for m in completed:
            winner = determine_winner(m)
            print(f"{m['match_id']}: {m['team_a']} {m['score_a']}-{m['score_b']} {m['team_b']} | Kết quả: {winner}")
    print(f"Tổng số trận đã hoàn thành: {len(completed)}")
    logging.info("User generated tournament report.")

# Logic menu chính...
# 2. Unit Test (test_matches.py)
# File này đảm bảo logic cốt lõi (xác định người thắng) luôn chính xác bất kể thay đổi code sau này.


# import unittest
# from main import determine_winner

# class TestTournamentLogic(unittest.TestCase):
#     def test_team_a_wins(self):
#         match = {"team_a": "T1", "team_b": "GenG", "score_a": 2, "score_b": 0, "status": "Completed"}
#         self.assertEqual(determine_winner(match), "T1")

#     def test_draw(self):
#         match = {"team_a": "JDG", "team_b": "BLG", "score_a": 1, "score_b": 1, "status": "Completed"}
#         self.assertEqual(determine_winner(match), "Draw")

#     def test_pending(self):
#         match = {"team_a": "G2", "team_b": "FNC", "score_a": 0, "score_b": 0, "status": "Pending"}
#         self.assertEqual(determine_winner(match), "Not Started")

# if __name__ == '__main__':
#     unittest.main()