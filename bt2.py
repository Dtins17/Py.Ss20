# (1) Phân tích lỗi (Code Review)
# Tại sao có IndexError ở dòng r = p[2]?

# Với "Levi": Tuple là ("Levi", 120, 2500), có 3 phần tử (index 0, 1, 2). Vì vậy p[2] truy xuất được giá trị 2500.

# Với "SofM": Tuple chỉ là ("SofM", 150), chỉ có 2 phần tử (index 0, 1). Khi gọi p[2], Python không tìm thấy vị trí thứ 3 trong bộ nhớ, dẫn đến lỗi "out of range" (vượt quá giới hạn).

# Lỗi khi xử lý "Optimus":

# Nếu sửa dữ liệu "SofM", chương trình sẽ chạy đến "Optimus": ("Optimus", 100, "N/A").

# Lỗi sẽ xảy ra tại dòng: b = (m * 10) + (int(r) * 0.5).

# Tên lỗi là: ValueError: invalid literal for int() with base 10: 'N/A'. Vì hàm int() không thể chuyển đổi chuỗi văn bản "N/A" thành số nguyên.

# Kỹ năng Debug: Lệnh print("Đang xử lý:", p) đóng vai trò như một "hộp đen" ghi lại trạng thái của hệ thống. Trước khi sập, nó sẽ in ra bản ghi hiện tại, giúp lập trình viên xác định ngay lập tức tuyển thủ nào đang chứa dữ liệu lỗi, thay vì phải đoán mò trong hàng nghìn dòng dữ liệu.

# Đặt tên biến theo Clean Code:

# ds -> player_records

# p -> record

# t -> name

# m -> matches

# r -> mmr_value

# b -> bonus_rp

# (2) Refactoring: Mã nguồn chuẩn (Clean Code & Robust)
# Dưới đây là giải pháp đã được tối ưu hóa, đảm bảo tính ổn định và dễ bảo trì:


def calculate_bonus(matches, mmr):
    """Tính toán thưởng RP dựa trên số trận và điểm MMR."""
    return (matches * 10) + (int(mmr) * 0.5)

def process_rewards(player_records):
    print("--- BẢNG TÍNH THƯỞNG RP ---")
    
    for record in player_records:
        try:
            # Giải nén thông tin từ bản ghi
            name = record[0]
            matches = record[1]
            mmr = record[2] # Có thể gây ra IndexError nếu thiếu phần tử
            
            # Tính toán thưởng
            bonus = calculate_bonus(matches, mmr)
            print(f"Tuyển thủ {name} nhận được {bonus} RP")
            
        except IndexError:
            print(f"{record[0]}: Lỗi - Hồ sơ bị thiếu thông tin!")
            continue
        except ValueError:
            print(f"{record[0]}: Lỗi - Dữ liệu MMR không hợp lệ!")
            continue
        except Exception as e:
            print(f"Đã xảy ra lỗi không xác định với hồ sơ {record}: {e}")
            continue

# Dữ liệu thực tế từ API
data = [
    ("Levi", 120, 2500),
    ("SofM", 150),
    ("Optimus", 100, "N/A")
]

# Thực thi hệ thống
process_rewards(data)