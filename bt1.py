# (1) Phân tích lỗi (Code Review)
# Tại sao có ZeroDivisionError?
# Trong toán học và lập trình, không thể thực hiện phép chia cho 0. Khi xử lý "ShowMaker", biến deaths nhận giá trị là "0", ép kiểu sang int thành 0. Phép tính (15 + 10) / 0 đã kích hoạt ngoại lệ ZeroDivisionError, làm dừng thực thi chương trình ngay lập tức.

# Nếu xử lý Chovy, lỗi gì sẽ xảy ra?
# Nếu xóa ShowMaker, chương trình sẽ gặp ValueError. Nguyên nhân là hàm int("ba") không thể chuyển đổi chuỗi chứa ký tự chữ thành số nguyên, dẫn đến lỗi ngoại lệ khi thực hiện ép kiểu.

# Đánh giá đặt tên biến:
# Cách đặt tên ds, x, n, k, d, a là ví dụ điển hình của "Code gây nhiễu". Nó buộc người đọc phải thuộc lòng ngữ cảnh thay vì hiểu code qua tên gọi.

# Gợi ý đổi tên: ds -> players_list, x -> player_record, n -> name, k -> kills, d -> deaths, a -> assists.

# Lợi ích của việc tách hàm theo DRY:
# Tách hàm calculate_kda giúp chúng ta cô lập logic tính toán. Nếu sau này quy tắc tính KDA thay đổi (ví dụ: cần thêm trọng số), chúng ta chỉ cần sửa tại một nơi duy nhất, thay vì phải tìm sửa trong toàn bộ hệ thống. Đồng thời, việc tách hàm giúp code dễ kiểm thử (Unit Test) hơn.

# (2) Refactoring: Mã nguồn chuẩn (Clean Code & Robust)
# Dưới đây là bản code đã được tối ưu hóa, đảm bảo hệ thống vận hành bền bỉ:


def calculate_kda(kills, deaths, assists):
    """Tính toán chỉ số KDA dựa trên công thức chuẩn."""
    if deaths == 0:
        # Sử dụng Kills + Assists nếu không chết mạng nào để biểu thị KDA vô cực/hoàn hảo
        return (kills + assists) 
    return (kills + assists) / deaths

def process_tournament_stats(players_stats):
    print("--- BẢNG XẾP HẠNG KDA ---")
    
    for player in players_stats:
        name, kills_str, deaths_str, assists_str = player
        
        try:
            # Ép kiểu dữ liệu
            kills = int(kills_str)
            deaths = int(deaths_str)
            assists = int(assists_str)
            
            # Tính toán
            kda = calculate_kda(kills, deaths, assists)
            
            # Xử lý hiển thị đặc biệt cho Perfect Game
            if deaths == 0:
                print(f"Tuyển thủ {name}: KDA Hoàn hảo (Perfect Game)! (Điểm số: {kda})")
            else:
                print(f"Tuyển thủ {name} có chỉ số KDA là: {kda:.2f}")
                
        except ValueError:
            print(f"Tuyển thủ {name}: Lỗi dữ liệu không hợp lệ!")
            continue
        except Exception as e:
            print(f"Tuyển thủ {name}: Đã xảy ra lỗi không xác định: {e}")
            continue

# Dữ liệu kiểm thử
data = [
    ("Faker", "10", "2", "8"),
    ("ShowMaker", "15", "0", "10"),
    ("Chovy", "12", "ba", "5")
]

# Chạy hệ thống
process_tournament_stats(data)
