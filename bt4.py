import logging

logging.basicConfig(
    filename="roster_app.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    
)

roster_app = logging.getLogger()

roster = [
    {
        "player_id": "P01",
        "name": "Faker",
        "role": "Mid Lane",
        "salary": 5000.0,
        "status": "Active"
    },
    {
        "player_id": "P02",
        "name": "Oner",
        "role": "Jungle",
        
        "status": "Active"
    },
    {
        "player_id": "P03",
        "name": "Ruler",
        "role": "ADC",
        "salary": 6000.0,
        "status": "Benched" 
    }
]

def display_roster(roster_list):
    global roster_app
    print("--- ĐỘI HÌNH RIKKEI ESPORTS ---\n"
          "ID       | Tên tuyển thủ        | Vị trí          | Lương        | Trạng thái\n"
          "--------------------------------------------------------------------------------"
          )
    for i in roster_list:
        if i["status"] == "Benched":
            print(f"{i["player_id"]}      | {i["name"]} [DỰ BỊ]        | {i["role"]}             | {i["salary"]}      | {i["status"]}")
        else:
            print(f"{i["player_id"]}      | {i["name"]}                | {i["role"]}             | {i["salary"]}      | {i["status"]}")
    roster_app.info("Coach viewed the team roster.")

def sign_player(roster_list):
    print("--- CHIÊU MỘ TUYỂN THỦ MỚI ---")
    while True:
        found = False
        new_id = input("Nhập mã tuyển thủ: ").strip().upper()
        if new_id == "":
            print("Không được để trống mã tuyển thủ")
        else:
            for i in roster_list:
                if i["player_id"] == new_id:
                    found = True
                    print("Mã tuyển thủ này đã tồn tại")
                    roster_app.warning(f"Failed to sign player - Duplicate player ID {new_id}")
            if not found:
                break
    while True:
        new_name = input("Nhập tên tuyển thủ: ").strip().title()
        if new_name == "":
            print("Không để trống tên tuyển thủ")
        else:
            break
    while True:
        new_role = input("Nhập vị trí thi đấu: ").strip().title()
        if new_role == "":
            print("Không để trống vị trí tuyển thủ")
        else:
            break
    while True:
        new_salary = input("Nhập mức lương hàng tháng: ").strip()
        if new_salary == "":
            print("Không để trống mức lương tuyển thủ")
            roster_app.warning("Failed to sign player - Invalid salary input")
        elif not new_salary.isdigit():
            print("Mức lương tuyển thủ cần là một số dương ")
            roster_app.warning("Failed to sign player - Invalid salary input")
        else:
            salary = float(new_salary)
            if salary<=0:
                print("Mức lương tuyển thủ cần là một số dương ")
                roster_app.warning("Failed to sign player - Invalid salary input")
            else:
                break
    roster_list.append( {
        "player_id": new_id,
        "name": new_name,
        "role": new_role,
        "salary": salary,
        "status": "Active"
    })
    roster_app.info(f"Signed new player {new_name} with salary {salary}")
    print(f"Thành công: Đã chiêu mộ tuyển thủ {new_name}.")

def update_player_status(roster_list):
    global roster_app
    print("--- CẬP NHẬT LƯƠNG & TRẠNG THÁI THI ĐẤU ---")
    while True:
        found = False
        new_id = input("Nhập mã tuyển thủ: ").strip().upper()
        if new_id == "":
            print("Không được để trống mã tuyển thủ")
        else:
            for i in roster_list:
                if i["player_id"] == new_id:
                    found = True
                    print(f"Tuyển thủ: {i["name"]}\n"
                          f"Vị trí: {i["role"]}\n"
                          f"Lương hiện tại: {i["salary"]}\n"
                          f"Trạng thái hiện tại: {i["status"]}\n"
                          )
                    old_salary = i["salary"]
                    while True:
                        check_choice = input("""Bạn muốn cập nhật:
1. Cập nhật lương
2. Cập nhật trạng thái thi đấu
3. Về menu chính 
Chọn chức năng cập nhật (1-2): """).strip()
                        if check_choice == "":
                            print("Invalid menu choice selected")
                        elif not check_choice.isdigit():
                            print("Invalid menu choice selected")
                        else:
                            choice = int(check_choice)
                            match choice:
                                case 1:
                                    while True:
                                        new_salary = input("Nhập mức lương hàng tháng: ").strip()
                                        if new_salary == "":
                                            print("Không để trống mức lương tuyển thủ")
                                            roster_app.warning("Failed to sign player - Invalid salary input")
                                        elif not new_salary.isdigit():
                                            print("Mức lương tuyển thủ cần là một số dương ")
                                            roster_app.warning("Failed to sign player - Invalid salary input")
                                        else:
                                            salary = float(new_salary)
                                            if salary<=0:
                                                print("Mức lương tuyển thủ cần là một số dương ")
                                                roster_app.warning("Failed to sign player - Invalid salary input")
                                            else:
                                                i["salary"] = salary
                                                print("Thành công: Đã cập nhật lương cho tuyển thủ P01.")
                                                roster_app.info(f"Updated player {new_id} salary from {old_salary} to {salary}")
                                                break
                                case 2:
                                    while True:
                                        check_pick = input("""Chọn trạng thái mới:
1. Active
2. Benched
Nhập lựa chọn trạng thái (1-2): """).strip()
                                        if check_pick == "":
                                            print("Invalid menu choice selected")
                                        elif not check_pick.isdigit():
                                            print("Invalid menu choice selected")
                                        else:
                                            pick = int(check_pick)
                                            match pick:
                                                case 1:
                                                    i["status"] = "Active"
                                                    print(f"Thành công: Đã cập nhật trạng thái cho tuyển thủ {new_id}.")
                                                    break
                                                case 2:
                                                    i["status"] = "Benched"
                                                    print(f"Thành công: Đã cập nhật trạng thái cho tuyển thủ {new_id}.")
                                                    break
                                                case _:
                                                    print("Invalid menu choice selected")
                                case 3:
                                    print("Back to main menu")
                                    break
                                case _:
                                    print("Invalid menu choice selected")
                    
            if not found:
                print(f"Không tìm thấy tuyển thủ mang mã {new_id}.")
                roster_app.warning(f"Failed to update player - Player ID {new_id} not found")
            else:
                break

def generate_payroll_report(roster_list):
    global roster_app 
    total = 0
    print("--- BÁO CÁO QUỸ LƯƠNG HÀNG THÁNG ---\n"
          "ID       | Tên tuyển thủ   | Trạng thái | Lương gốc    | Lương thực nhận\n"
          "--------------------------------------------------------------------------------"
          )
    for i in roster_list:
        if "salary" not in i:
            print("Lỗi: Một tuyển thủ đang bị thiếu dữ liệu.")
            total = 0
        elif i["status"] == "Active":
            real_salary = float(i["salary"])
        elif i["status"] == "Benched":
            real_salary = float(i["salary"])/2
        elif "salary" in i:
            print(f"{i["player_id"]}      | {i["name"]}           | {i["status"]}     | {i["salary"]}      | {real_salary}")
            total+= real_salary
    print("--------------------------------------------------------------------------------\n"
          f"Tổng quỹ lương hàng tháng: {total:,}")
    roster_app.info(f"Generated monthly payroll report. Total: {total}")

while True:
    check_decision = input("""===== HỆ THỐNG QUẢN LÝ ĐỘI HÌNH RIKKEI ESPORTS ===== 
1. Xem đội hình thi đấu hiện tại
2. Chiêu mộ tuyển thủ mới
3. Cập nhật lương & Trạng thái thi đấu
4. Báo cáo quỹ lương hàng tháng
5. Thoát hệ thống
================================================== 
Chọn chức năng (1-5):  """).strip()
    if check_decision == "":
        print("Invalid menu choice selected")
    elif not check_decision.isdigit():
        print("Invalid menu choice selected")
    else:
        decision = int(check_decision)
        match decision:
            case 1:
                if len(roster)<=0:
                    print("Đội hình hiện đang trống.")
                else:
                    display_roster(roster)
            case 2:
                sign_player(roster)
            case 3:
                update_player_status(roster)
            case 4:
                if len(roster)<=0:
                    print("--- BÁO CÁO QUỸ LƯƠNG HÀNG THÁNG ---\n"
                          "Đội hình hiện đang trống. Tổng quỹ lương: 0.0"
                          )
                else:
                    generate_payroll_report(roster)
            case 5:
                print("Thanks for using")
                roster_app.info("User have left the programn")
                break
            case _:
                print("Invalid menu choice selected")

'''
Bẫy 1 — Dữ liệu rỗng (KeyError): Giả sử API cung cấp dữ liệu bị lỗi, một tuyển thủ bị thiếu key "status". Hệ thống phải bẫy lỗi KeyError để hiển thị trạng thái mặc định là "Unknown" thay vì sập toàn bộ tính năng in danh sách (Chức năng 1).
    sử dụng try-except hoặc if-else để kiểm tra sự tồn tại của key trong tuple 
Bẫy 2 — Lỗi Logic Ẩn (Cần Debugging): Trong code cũ (nếu có), quỹ lương của tuyển thủ Benched đang bị cộng 100%. Bạn phải dùng công cụ Debug (đặt Breakpoint) trên IDE để theo dõi cách dòng tiền được cộng dồn và sửa lại công thức chia đôi lương cho tuyển thủ dự bị.
    có thể dùng if-else để tính 2 phép tính khác nhau với hai status khác nhau 
Bẫy 3 — Mã rác: Tự động .strip().upper() mọi mã ID HLV nhập vào để kiểm tra chính xác.
    .strip().upper() mọi mã ID HLV nhập vào để kiểm tra chính xác.
'''