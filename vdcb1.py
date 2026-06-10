
# Code chưa sạch vì đặt tên biến theo kiểu viết tắt x,d,k,d,a
# Nên tách phần tính toán kda ra 1 hàm riêng
# Lỗi x[2] = "ba" nên sẽ báo lỗi và dừng luôn chương trình
# Sửa
import pytest
tournament_data = [
    ("Faker", "10", "2", "8"),       
    ("ShowMaker", "15", "0", "10"),  
    ("Chovy", "12", "ba", "5"),      
]

def calculate_kda(kills: str, deaths: str, assists: str) -> float:
    int_kills = int(kills)
    int_deaths = int(deaths)
    int_assists = int(assists)
    
    kda_value = (int_kills + int_assists) / int_deaths
    return kda_value


def display_tournament(player_stats_list):
    """
    Hàm chính duyệt danh sách tuyển thủ và in bảng xếp hạng.
    Sử dụng try-except để bẫy lỗi và đảm bảo hệ thống không bị sập.
    """
    print("--- BẢNG XẾP HẠNG KDA ---")
    
    for player_record in player_stats_list:
        player_name = player_record[0]
        kills = player_record[1]
        deaths = player_record[2]
        assists = player_record[3]
        
        try:
            kda = calculate_kda(kills, deaths, assists)
            print(f"Tuyển thủ {player_name} có chỉ số KDA là: {kda:.1f}")
            
        except ZeroDivisionError:
            print(f"[{player_name}]: KDA Hoàn hảo (Perfect Game)!")
            
        except ValueError:
            print(f"[{player_name}]: Lỗi dữ liệu không hợp lệ!")
            
display_tournament(tournament_data)