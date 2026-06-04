'''
INPUT 
YÊU CẦU NGƯỜI DÙNG NHẬP VÀO CÁC LỰA CHỌN
CÁC VALIDATE YÊU CẦU
VALIDATE GENDER
VALIDATE RỖNG, TRÙNG
CÁC CHỨC NĂNG CHÍNH
1. HIỂN THỊ DANH SÁACH BỆNH NHÂN
2.TIẾP NHẬN BỆNH NHÂN
3.CẬP NHẬT THEO ID BỆNH NHÂN
4. TÌM KIẾM THEO TÊN BỆNH 
5. THOÁT CT
CÁC PHƯƠNG THỨC DÙNG TRONG BÀI
.strip()
.upper()
.title()
.capitalize()
.lower()

Trong Python, khi truyền List vào hàm, thực chất là truyền tham chiếu đến đối tượng List.
'''
patients = [
	["BN001", "Nguyen Van A", "Nam", "Viem Phoi"],
	["BN002", "Tran Thi B", "Nu", "Sot Xuat Huyet"]
]
def validate_gender(gender_input):
    gender = gender_input.strip().lower()
    return gender in ["nam", "nu"] 
def find_patient_index(patient_list, patient_id):
    patient_id = patient_id.strip().upper()

    for index, item in enumerate(patient_list):
        if item[0] == patient_id:
            return index

    return -1
def display_patients(patient_list):
    if patient_list == []:
        print('danh sách trống')
    else:
        print("---DANH SÁCH BỆNH NHÂN ĐANG ĐIỀU TRỊ---")
        for i,item in enumerate(patient_list,start=1):
            print(f'{i}. Mã: {item[0]} | Tên: {item[1]} | giới tính: {item[2]} | Bệnh: {item[3]}')
def add_patient(patient_list):
    input_id = input("Nhập mã bệnh nhân: ").strip().upper()
    if input_id == "":
        print("Mã bệnh nhân không được để trống")
        return
    for item in patient_list:
        if input_id == item[0]:
            print("Mã bệnh nhân đã tồn tại")
            return
    input_name = input("Nhập tên bệnh nhân: ").strip().title()
    if input_name == "":
        print("Tên bệnh nhân không được để trống")
        return
    while True:
        gender = input("Nhập giới tính Nam/Nu: ")
        if validate_gender(gender):
            gender = gender.strip().lower().capitalize()
            break
        print("Giới tính không hợp lệ, vui lòng nhập lại!")
    disease = input("Nhập chẩn đoán bệnh: ").strip().capitalize()
    new_patient = [
        input_id,
        input_name,
        gender,
        disease
    ]

    patient_list.append(new_patient)

    print("Tiếp nhận bệnh nhân thành công!")
def update_diagnosis(patient_list):
    patient_id = input("Nhập mã bệnh nhân cần cập nhật: ").strip().upper()
    if patient_id == "":
        print("Mã bệnh nhân không được để trống!")
        return
    index = find_patient_index(patient_list, patient_id)
    if index == -1:
        print(f"Không tìm thấy hồ sơ mang mã {patient_id}!")
        return

    print(f"Tìm thấy bệnh nhân: {patient_list[index][1]}")
    print(f"Chẩn đoán hiện tại: {patient_list[index][3]}")

    new_disease = input("Nhập chẩn đoán mới: ").strip().capitalize()

    if new_disease == "":
        print("Chẩn đoán bệnh không được để trống!")
        return

    patient_list[index][3] = new_disease

    print("Cập nhật chẩn đoán bệnh thành công!")
def search_by_disease(patient_list):
    keyword = input(
        "Nhập từ khóa tên bệnh: ").strip()
    if keyword == "":
        print("Từ khóa tìm kiếm không được để trống!")
        return
    count = 0
    print("Kết quả tìm kiếm:")
    for item in patient_list:
        if keyword.lower() in item[3].lower():
            count += 1
            print(f"{count}. Mã: {item[0]} | Tên: {item[1]} | Giới tính: {item[2]} | Bệnh: {item[3]}")
    if count == 0:
        print("Không tìm thấy bệnh nhân nào phù hợp.")
    print(
        f"\nCó tổng cộng {count} bệnh nhân "
        f"mắc bệnh liên quan đến '{keyword}'."
    )
option = 0
while option != "5":
    print('''
===== HỆ THỐNG QUẢN LÝ BỆNH NHÂN RIKKEI =====
1. Hiển thị danh sách bệnh nhân
2. Tiếp nhận bệnh nhân mới
3. Cập nhật chẩn đoán bệnh theo mã BN
4. Tìm kiếm và thống kê theo tên bệnh
5. Thoát chương trình
===========================================''')
    
    option = input("Nhập lựa chọn của bạn: ").strip()

    match option:
        case "1":
            display_patients(patients)

        case "2":
            add_patient(patients)

        case "3":
            update_diagnosis(patients)

        case "4":
            search_by_disease(patients)

        case "5":
            print("Cảm ơn bác sĩ đã sử dụng hệ thống!")

        case _:
            print("Lựa chọn không hợp lệ, ")