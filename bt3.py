patients = [
	["BN001", "Nguyen Van A", "Nam", "Viem Phoi"],
	["BN002", "Tran Thi B", "Nu", "Sot Xuat Huyet"]
]

def display_patients(patient_list):
    if not patient_list:
        print("Hiện không có bệnh nhân nào đang điều trị. ")
        return
    print("----- DANH SÁCH BỆNH NHÂN ĐANG ĐIỀU TRỊ -----")
    for index, patient in enumerate(patient_list, start=1):
        print(f"{index}. Mã: {patient[0]:<7} | Tên: {patient[1]:<15} | Giới tính: {patient[2]:<4} | Bệnh: {patient[3]}")

def find_patient_index(id_inp, patient_list):
    for index, patient in enumerate(patient_list):
        if id_inp == patient[0]:
            return index
        
    return -1

def validate_gender(gender_input):
    gender = ("Nam", "Nu")
    if gender_input not in gender:
        return False
    else:
        return True
    
    
def add_patient(patient_list):
    print("----- TIẾP NHẬN BỆNH NHÂN MỚI -----")
    id_inp = input("Nhập mã bệnh nhân: ").strip().upper()
    if  not id_inp:
        print("Mã bệnh nhân không được để trống!")
        return
    elif find_patient_index(id_inp, patient_list) != -1:
        print("Mã bệnh nhân đã tồn tại trong hệ thống, vui lòng kiểm tra lại!")
        return
    name_inp = input("Nhập tên bệnh nhân: ").strip().title()
    gender_input = input("Nhập giới tính Nam/Nu: ").strip().title()
    if not validate_gender(gender_input):
        print("Giới tính không hợp lệ!!!")
        return
    sick = input("Nhập chẩn đoán bệnh: ").strip().capitalize()
    
    new_patient = [id_inp, name_inp, gender_input, sick]
    patient_list.append(new_patient)
    print("Tiếp nhận bệnh nhân thành công!")


def update_diagnosis(patient_list):
    print("----- CẬP NHẬT CHẨN ĐOÁN BỆNH -----")
    id_inp = input("Nhập mã bệnh nhân: ").strip().upper()
    if  not id_inp:
        print("Mã bệnh nhân không được để trống!")
        return
    elif find_patient_index(id_inp, patient_list) == -1:
        print(f"Không tìm thấy hồ sơ mang mã {id_inp}!")
        return
    index = find_patient_index(id_inp, patient_list)
    name_inp = input("Nhập tên bệnh nhân: ").strip().title()
    gender_input = input("Nhập giới tính Nam/Nu: ").strip().title()
    if not validate_gender(gender_input):
        print("Giới tính không hợp lệ!!!")
        return
    sick = input("Nhập chẩn đoán bệnh: ").strip().capitalize()
    if not sick:
        print("Chẩn đoán bệnh không được để trống!")
        return
    patient_list[index][1] = name_inp
    patient_list[index][2] = gender_input
    patient_list[index][3] = sick
    
    print("Cập nhật chẩn đoán bệnh thành công!")
    
def search_by_disease(patient_list):
    print("----- TÌM KIẾM BỆNH NHÂN THEO TÊN BỆNH -----")
    search_inp = input("Nhập từ khóa tên bệnh: ").lower()
    if not search_inp:
        print("Từ khóa tìm kiếm không được để trống!")
        return
    search_list = [patient for patient in patient_list if patient[3].lower().find(search_inp) != -1]
    if not search_list:
        print("Không tìm thấy bệnh nhân nào phù hợp.")
        return
    display_patients(search_list)
    print(f"Có tổng cộng {len(search_list)} bệnh nhân mắc bệnh liên quan đến '{search_inp}'.")

def main():
    while True:
        choice = input("""
===== HỆ THỐNG QUẢN LÝ BỆNH NHÂN RIKKEI =====
1. Hiển thị danh sách bệnh nhân
2. Tiếp nhận bệnh nhân mới
3. Cập nhật chẩn đoán bệnh theo mã BN
4. Tìm kiếm và thống kê theo tên bệnh
5. Thoát chương trình
=============================================
Nhập lựa chọn của bạn: """)
        if choice.isdigit():
            choice = int(choice)
        else:
            print("Hãy nhập số nguyên 1-5")
            continue
        
        match choice:
            case 1:
                display_patients(patients)
                
            case 2:
                add_patient(patients)
                
            case 3:
                update_diagnosis(patients)
                
            case 4:
                search_by_disease(patients)
                
            case 5:
                print("Cảm ơn bác sĩ đã sử dụng hệ thống!")
                break
            
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")
                
main()