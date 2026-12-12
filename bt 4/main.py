"""Chương trình menu dòng lệnh lộ trình tài xế Ahamove. Chạy: python main.py"""
from lo_trinh import make_route, insert_stop, remove_stop, reverse_route, rotate_route


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== AHAMOVE - LỘ TRÌNH HÔM NAY =====")
    print("1. Xem lộ trình")
    print("2. Chèn điểm dừng")
    print("3. Xóa điểm dừng")
    print("4. Sắp lại lộ trình")
    print("5. Thoát")


def show_route(route):
    """Chức năng 1: In các điểm dừng theo thứ tự."""
    if len(route) == 0:
        print("Lộ trình chưa có điểm dừng.")
    else:
        for i in range(len(route)):
            print(f"{i + 1}. {route[i]}", end="")
            if i < len(route) - 1:
                print(" -> ", end="")
        print()


def read_pos(prompt):
    """Đọc vị trí; trả về None nếu dữ liệu không phải số nguyên."""
    value = input(prompt).strip()

    if value.startswith("-") or value.startswith("+"):
        digits = value[1:]
    else:
        digits = value

    if digits != "" and digits.isdigit():
        return int(value)
    else:
        return None


def input_insert(route):
    """Chức năng 2: Nhập và chèn một điểm dừng."""
    pos = read_pos("Vị trí chèn: ")

    if pos is None:
        print("Lỗi: Vị trí phải là số nguyên")
    elif pos < 1 or pos > len(route) + 1:
        print(f"Lỗi: Vị trí phải từ 1 đến {len(route) + 1}")
    else:
        name = input("Tên điểm dừng: ").strip()

        if len(name) < 1 or len(name) > 40:
            print("Lỗi: Tên điểm dừng phải có từ 1 đến 40 ký tự")
        else:
            shifts = insert_stop(route, pos, name)
            print(f"Đã chèn vào vị trí {pos} (dịch {shifts} điểm).")


def input_remove(route):
    """Chức năng 3: Nhập vị trí và xóa điểm dừng."""
    pos = read_pos("Vị trí xóa: ")

    if pos is None:
        print("Lỗi: Vị trí phải là số nguyên")
    elif pos < 1 or pos > len(route):
        print(f"Lỗi: Vị trí phải từ 1 đến {len(route)}")
    else:
        name, shifts = remove_stop(route, pos)
        print(f"Đã xóa {name} (dịch {shifts} điểm).")


def input_reorder(route):
    """Chức năng 4: Đảo ngược hoặc xoay lộ trình."""
    print("===== SẮP LẠI LỘ TRÌNH =====")
    print("1. Đảo ngược lộ trình")
    print("2. Bắt đầu từ điểm thứ k")
    choice = input("Chọn chức năng (1-2): ").strip()

    match choice:
        case "1":
            swaps = reverse_route(route)
            print(f"Đã đảo ngược ({swaps} lần đổi chỗ).")
        case "2":
            k = read_pos("Bắt đầu từ điểm thứ k: ")

            if k is None:
                print("Lỗi: Vị trí phải là số nguyên")
            elif k < 1 or k > len(route):
                print(f"Lỗi: Vị trí phải từ 1 đến {len(route)}")
            else:
                swaps = rotate_route(route, k)
                print(f"Đã xoay ({swaps} lần đổi chỗ).")
        case _:
            print("Lựa chọn không hợp lệ.")


def main():
    """Vòng lặp menu chính."""
    route = make_route()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        match choice:
            case "1":
                show_route(route)
            case "2":
                input_insert(route)
            case "3":
                input_remove(route)
            case "4":
                input_reorder(route)
            case "5":
                print("Chúc tài xế giao hàng thuận lợi!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
