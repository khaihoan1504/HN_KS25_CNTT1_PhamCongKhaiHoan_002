from tabulate import tabulate

class Student:
    def __init__ (self, id, name, theory_score, practice_score, assignment_score):
        self.id = id
        self.name = name
        self.theory_score = theory_score
        self.practice_score = practice_score
        self.assignment_score = assignment_score

        self.average_score = 0
        self.academic_type = ''

        self.calculate_average()
        self.classify_academic()

    def calculate_average(self):
        average = self.theory_score * 0.4 + self.practice_score * 0.4 + self.assignment_score * 0.2
        self.average_score = round(average, 2)

    def classify_academic(self):
        if 10 >= self.average_score >= 8:
            self.academic_type = 'Giỏi'
        elif self.average_score >= 6.5:
            self.academic_type = 'Khá'
        elif self.average_score >= 5:
            self.academic_type = 'Trung bình'
        else:
            self.academic_type = 'Yếu'
    
    def to_list(self):
        return [self.id, self.name, self.theory_score, self.practice_score, self.assignment_score, self.average_score, self.academic_type]


class StudentManager():
    def __init__(self):
        self.students = []

    def find_student_by_id(self, student_id):
        for student in self.students:
            if student.id == student_id:
                return student
        return None

    def show_all(self, custom_list = None):
        list_to_show = custom_list if custom_list is not None else self.students
        
        if not list_to_show:
            print('Danh sách sinh viên đang rỗng!')
            return
        
        list_to_show_data = [student.to_list() for student in list_to_show]
        headers = ['Mã sinh viên', 'Họ tên', 'Điểm lý thuyết', 'Điểm thực hành', 'Điểm bài tập', 'Điểm tổng kết', 'Học lực']
        print(tabulate(list_to_show_data, headers=headers, tablefmt='fancy_grid'))

    def add_student(self):
        id = get_str_inp('Nhập mã sinh viên: ')
        if self.find_student_by_id(id) is not None:
            print('Mã sinh viên đã tồn tại!')
            return
        name = get_str_inp('Nhập họ tên sinh viên: ')
        theory_score = get_valid_score('Điểm lý thuyết: ')
        practice_score = get_valid_score('Điểm thực hành: ')
        assignment_score = get_valid_score('Điểm bài tập: ')
        
        new_student = Student(id, name, theory_score, practice_score, assignment_score)
        self.students.append(new_student)
        print('Thêm sinh viên thành công!')

    def update_student(self):
        id_to_update = get_str_inp('Nhập mã sinh viên cần cập nhật: ')
        student_to_update = self.find_student_by_id(id_to_update)
        
        if student_to_update:
            print(f"Cập nhật điểm cho sinh viên: {student_to_update.name} (Mã SV: {student_to_update.id})")
            theory_score = get_valid_score('Nhập điểm lý thuyết mới: ')
            practice_score = get_valid_score('Nhập điểm thực hành mới: ')
            assignment_score = get_valid_score('Nhập điểm bài tập mới: ')
            
            student_to_update.theory_score = theory_score
            student_to_update.practice_score = practice_score
            student_to_update.assignment_score = assignment_score
            
            student_to_update.calculate_average()
            student_to_update.classify_academic()
            
            print('Cập nhật điểm sinh viên thành công!')
        else:
            print('Không tìm thấy sinh viên cần cập nhật!')

    def delete_student(self):
        id_to_delete = get_str_inp('Nhập mã sinh viên cần xóa: ')
        student_to_delete = self.find_student_by_id(id_to_delete)
        
        if student_to_delete:
            print(f"Bạn đang muốn xóa sinh viên: {student_to_delete.name} (Mã SV: {student_to_delete.id})")
            confirm = get_yes_no_input('Bạn có chắc muốn xóa sinh viên này không? (Y/N): ')
            
            if confirm == 'Y':
                self.students.remove(student_to_delete)
                print('Xóa sinh viên thành công!')
            elif confirm == 'N':
                print('Đã hủy thao tác xóa!')
        else:
            print('Không tìm thấy sinh viên cần xóa!')

    def search_student(self):
        keyword = get_str_inp('Nhập từ khóa tìm kiếm theo tên: ')
        
        found_students = []
        for student in self.students:
            if keyword.lower() in student.name.lower():
                found_students.append(student)
        
        if found_students:
            print(f"Tìm thấy {len(found_students)} sinh viên phù hợp:")
            self.show_all(found_students)
        else:
            print('Không tìm thấy sinh viên phù hợp!')

def get_choice_inp(label):
    while True:
        try:
            value = input(f'{label}')
            if not value.strip():
                print('Lựa chọn không được để trống!')
                continue
            value = int(value)
            return value 
        except ValueError:
            print('Lựa chọn không hợp lệ. Vui lòng nhập một số!')
            print()
            
def get_str_inp(label):
    while True:
        value = input(f'{label}')
        if not value.strip():
            print('Không được để trống!')
            continue
        return value

def get_valid_score(label):
    while True:
        try:
            score = float(input(f'{label}'))
            if not 0 <= score <= 10:
                print('Điểm phải nằm trong phạm vi từ 0 đến 10.')
                continue
            return score
        except ValueError:
            print('Điểm phải là một số hợp lệ!')

def get_yes_no_input(prompt):
    while True:
        choice = input(prompt).strip().upper()
        if choice in ['Y', 'N']:
            return choice
        else:
            print('Lựa chọn không hợp lệ. Vui lòng nhập Y hoặc N.')

manager = StudentManager()

while True:
    print('''================ MENU ================
1. Hiển thị danh sách sinh viên
2. Thêm sinh viên mới
3. Cập nhật điểm sinh viên
4. Xóa sinh viên
5. Tìm kiếm sinh viên
6. Thoát
=====================================''')
    choice = get_choice_inp('Nhập lựa chọn của bạn: ')
    print()
    
    match choice:
        case 1:
            manager.show_all()
            print()
        case 2:
            manager.add_student()
            print()
        case 3:
            manager.update_student()
            print()
        case 4:
            manager.delete_student()
            print()
        case 5:
            manager.search_student()
            print()
        case 6:
            print('Cảm ơn bạn đã sử dụng hệ thống quản lý sinh viên!')
            break
        case _:
            print('Lựa chọn không hợp lệ. Vui lòng chọn từ 1 đến 6.')
            print()