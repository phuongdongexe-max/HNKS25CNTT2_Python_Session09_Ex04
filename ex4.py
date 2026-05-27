order_list = [
    "GE001 - PENDING",
    "GE002 - DELIVERING",
    "GE003 - CANCELLED"
]

while True:
    print("\n--- HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS ---")
    print("1. Hiển thị danh sách đơn hàng")
    print("2. Cập nhật danh sách đơn hàng")
    print("3. Thống kê đơn hàng theo trạng thái")
    print("4. Thoát chương trình!")
    
    choice = input("> Nhập lựa chọn: ").strip()
    
    match choice:
        # CHỨC NĂNG 1: Hiển thị danh sách
        case "1":
            print("\n--- Danh sách đơn hàng hiện tại ---")
            if len(order_list) == 0:
                print("Danh sách đơn hàng hiện đang trống.")
            else:
                for order in range(len(order_list)):
                    print(f"{order + 1}. {order_list[order]}")
            print("-" * 35)
        
        # CHỨC NĂNG 2: Cập nhật danh sách
        case "2":
            while True:
                print("\n----- CẬP NHẬT DANH SÁCH ĐƠN HÀNG -----")
                print("1. Thêm đơn hàng mới")
                print("2. Sửa đơn hàng theo vị trí")
                print("3. Xóa đơn hàng theo vị trí")
                print("4. Quay lại menu chính")
                
                sub_choice = input("> Nhập lựa chọn của bạn: ").strip()
                
                match sub_choice:
                    case "1":
                        order_id = input("Nhập mã đơn hàng: ").strip().upper()
                        status = input("Nhập trạng thái đơn: ").strip().upper()
                        new_order = f"{order_id} - {status}"
                        order_list.append(new_order)
                        print(f"Đã thêm thành công: {new_order}")
                        
                    case "2":
                        pos_input = input("Nhập vị trí đơn hàng cần sửa: ").strip()
                        
                        # Kiểm tra xem chuỗi nhập vào có phải là số không
                        if pos_input.isdigit():
                            pos = int(pos_input) # Ép kiểu an toàn vì chắc chắn là số
                            if 1 <= pos <= len(order_list):
                                print("Nhập thông tin mới cho đơn hàng:")
                                order_id = input("Nhập mã đơn hàng: ").strip().upper()
                                status = input("Nhập trạng thái đơn: ").strip().upper()
                                updated_order = f"{order_id} - {status}"
                                
                                order_list[pos - 1] = updated_order
                                print("Cập nhật thành công!")
                            else:
                                print("Không tồn tại đơn hàng ở vị trí này!")
                        else:
                            print("Vị trí không hợp lệ! Vui lòng chỉ nhập số dương.")
                            
                    case "3":
                        pos_input = input("Nhập vị trí đơn hàng cần xóa: ").strip()
                        
                        # Kiểm tra xem chuỗi nhập vào có phải là số không
                        if pos_input.isdigit():
                            pos = int(pos_input)
                            if 1 <= pos <= len(order_list):
                                deleted_order = order_list.pop(pos - 1)
                                print(f"Đã xóa thành công: {deleted_order}")
                            else:
                                print("Không tồn tại đơn hàng ở vị trí này!")
                        else:
                            print("Vị trí không hợp lệ! Vui lòng chỉ nhập số dương.")
                            
                    case "4":
                        break
                        
                    case _:
                        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")

        # CHỨC NĂNG 3: Thống kê đơn hàng
        case "3":
            stats = {
                "PENDING": 0,
                "DELIVERING": 0,
                "COMPLETED": 0,
                "CANCELLED": 0
            }
            
            for order in order_list:
                parts = order.split(" - ")
                if len(parts) == 2:
                    status = parts[1]
                    if status in stats:
                        stats[status] += 1
                    else:
                        stats[status] = stats.get(status, 0) + 1

            print("\n--- THỐNG KÊ ĐƠN HÀNG ---")
            for status, count in stats.items():
                print(f"{status}: {count}")
            print(f"Tổng số đơn hàng: {len(order_list)}")

        # CHỨC NĂNG 4: Thoát chương trình
        case "4":
            print("Thoát chương trình. Hẹn gặp lại!")
            break
            
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")