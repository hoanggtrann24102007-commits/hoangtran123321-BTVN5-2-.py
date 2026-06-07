import datetime

er_patients = [
    "ER01|Nguyen Van Quan|HR:115|TEMP:39.5",
    "ER02|Tran Thi Binh|HR:80|TEMP:37.0",
    "ER03|Le Van Cuong|HR:130|TEMP:38.2"
]


def clean_name(name):
    return name.replace("-", " ").strip().title()


def find_index(records, er_id):
    er_id = er_id.strip().upper()
    for i, r in enumerate(records):
        if r.startswith(er_id):
            return i
    return -1


def display_dashboard(patients):
    if not patients:
        print("Khoa cấp cứu hiện đang trống.")
        return

    print("BẢNG THEO DÕI CA CẤP CỨU")
    for i, p in enumerate(patients):
        parts = p.split("|")
        hr = parts[2].split(":")[1]
        temp = parts[3].split(":")[1]
        print(f"{i+1}. [{parts[0]}] {parts[1]} | Nhịp tim: {hr} bpm | Nhiệt độ: {temp} °C")


def admit_patient(patients):
    er_id = input("Nhập mã ER: ").strip().upper()
    if not er_id:
        print("Mã ER không được để trống!")
        return

    if any(p.startswith(er_id) for p in patients):
        print("Mã ca cấp cứu đã tồn tại!")
        return

    name = input("Nhập tên bệnh nhân: ").strip()
    if not name:
        print("Tên bệnh nhân không được để trống!")
        return

    name = clean_name(name)

    hr = input("Nhập nhịp tim HR: ").strip()
    if not hr.isdigit() or int(hr) <= 0:
        print("Sinh hiệu không hợp lệ, vui lòng nhập số lớn hơn 0!")
        return

    temp = input("Nhập nhiệt độ TEMP: ").strip()
    try:
        temp = float(temp)
    except:
        print("Sinh hiệu không hợp lệ, vui lòng nhập số lớn hơn hoặc bằng 36.5!")
        return

    if temp < 36.5:
        print("Sinh hiệu không hợp lệ, vui lòng nhập số lớn hơn hoặc bằng 36.5!")
        return

    record = f"{er_id}|{name}|HR:{hr}|TEMP:{temp}"
    patients.append(record)
    print("Tiếp nhận ca cấp cứu mới thành công!")
    print(record)


def update_vitals(patients):
    er_id = input("Nhập mã ER cần cập nhật: ").strip().upper()
    idx = find_index(patients, er_id)

    if idx == -1:
        print("Không tìm thấy bệnh nhân. Vui lòng kiểm tra lại mã ER!")
        return

    parts = patients[idx].split("|")

    print(f"Tìm thấy bệnh nhân: {parts[1]}")
    print(f"Sinh hiệu hiện tại: {parts[2]} | {parts[3]}")

    print("1. Nhịp tim HR")
    print("2. Nhiệt độ TEMP")

    choice = input("Chọn loại sinh hiệu: ").strip()

    if choice == "1":
        new_hr = input("Nhập nhịp tim mới: ").strip()
        if not new_hr.isdigit() or int(new_hr) <= 0:
            print("Sinh hiệu không hợp lệ, vui lòng nhập số lớn hơn 0!")
            return
        parts[2] = f"HR:{new_hr}"

    elif choice == "2":
        new_temp = input("Nhập nhiệt độ mới: ").strip()
        try:
            new_temp = float(new_temp)
        except:
            print("Sinh hiệu không hợp lệ, vui lòng nhập số lớn hơn hoặc bằng 36.5!")
            return
        if new_temp < 36.5:
            print("Sinh hiệu không hợp lệ, vui lòng nhập số lớn hơn hoặc bằng 36.5!")
            return
        parts[3] = f"TEMP:{new_temp}"

    else:
        print("Lựa chọn không hợp lệ. Vui lòng chọn 1 hoặc 2!")
        return

    patients[idx] = "|".join(parts)
    print("Cập nhật thành công!")


def trigger_red_alert(patients):
    if not patients:
        print("Khoa cấp cứu hiện đang trống.")
        return

    print("!!! BÁO ĐỘNG ĐỎ !!!")

    count = 0

    for i, p in enumerate(patients):
        parts = p.split("|")
        hr = int(parts[2].split(":")[1])
        temp = float(parts[3].split(":")[1])

        if hr > 100 or temp >= 39:
            print(f"{i+1}. [{parts[0]}] {parts[1]} | {parts[2]} | {parts[3]} | CẦN XỬ LÝ KHẨN CẤP")
            count += 1

    if count == 0:
        print("Không có bệnh nhân nguy kịch tại thời điểm hiện tại.")
    else:
        print("Tổng số ca nguy kịch:", count)


def discharge_patient(patients):
    er_id = input("Nhập mã ER cần xóa khỏi hệ thống: ").strip().upper()

    if not er_id:
        print("Mã ER không được để trống!")
        return

    idx = find_index(patients, er_id)

    if idx == -1:
        print("Không tìm thấy bệnh nhân. Vui lòng kiểm tra lại mã ER!")
        return

    name = patients[idx].split("|")[1]
    patients.pop(idx)
    print(f"Đã chuyển khoa thành công cho bệnh nhân {name}!")


while True:
    print("""
1. Bảng theo dõi bệnh nhân
2. Tiếp nhận ca cấp cứu mới
3. Cập nhật lại sinh hiệu
4. BÁO ĐỘNG ĐỎ
5. Xuất viện / Chuyển khoa
6. Thoát
""")

    chooice = int(input("Chọn chức năng (1-6): ").strip())

    if chooice == 1:
        display_dashboard(er_patients)
    elif chooice == 2:
        admit_patient(er_patients)
    elif chooice == 3:
        update_vitals(er_patients)
    elif chooice == 4:
        trigger_red_alert(er_patients)
    elif chooice == 5:
        discharge_patient(er_patients)
    elif chooice == 6:
        print("Kết thúc ca trực")
        break
    else:
        print("Lựa chọn không hợp lệ")