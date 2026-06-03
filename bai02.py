import os

employee_info = {
    "id": "NV001",
    "name": "Nguyen Van A",
    "position": "Nhan vien",
    "salary": 15000000
}

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def main():
    employee_id = employee_info["id"]
    employee_name = employee_info["name"]
    employee_length = len(employee_info)
    
    employee_info["salary"] = 16000000
    employee_info["status"] = "Active"
    
    print(f"Mã nhân viên: {employee_id}")
    print(f"Tên nhân viên: {employee_name}")
    print(f"Số lượng thông tin: {employee_length}")
    print(f"Thông tin nhân viên cập nhật: {employee_info}")

if __name__ == "__main__":
    main()
