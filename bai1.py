from abc import ABC, abstractmethod
from typing import Any


class BaseEmployee(ABC):
    company_name = "Rikkei Education"
    base_salary_rate = 3_000_000

    def __init__(self, employee_code: str, full_name: str):
        if not self.validate_employee_code(employee_code):
            raise ValueError("Mã nhân sự không hợp lệ! Phải gồm đúng 10 ký tự và bắt đầu bằng RKE.")

        self.__employee_code = employee_code
        self.__full_name = ""
        self.__working_hours = 0
        self.full_name = full_name

    @property
    def employee_code(self):
        return self.__employee_code

    @property
    def full_name(self):
        return self.__full_name

    @full_name.setter
    def full_name(self, value):
        if not value or len(value.strip()) == 0:
            raise ValueError("Họ tên không được để trống.")

        self.__full_name = " ".join(value.strip().upper().split())

    @property
    def working_hours(self):
        return self.__working_hours

    def add_working_hours(self, hours):
        if hours <= 0:
            raise ValueError("Số liệu cập nhật hiệu suất không được nhỏ hơn hoặc bằng 0")

        self.__working_hours += hours

    @abstractmethod
    def calculate_salary(self):
        pass

    @abstractmethod
    def update_kpi(self, progress):
        pass

    def __add__(self, other: Any):
        if isinstance(other, BaseEmployee):
            return self.working_hours + other.working_hours

        return NotImplemented

    def __lt__(self, other: Any):
        if isinstance(other, BaseEmployee):
            return self.working_hours < other.working_hours

        return NotImplemented

    @staticmethod
    def validate_employee_code(emp_code):
        return isinstance(emp_code, str) and len(emp_code) == 10 and emp_code.startswith("RKE")

    @classmethod
    def update_base_salary_rate(cls, new_rate):
        if new_rate <= 0:
            raise ValueError("Mức lương cơ sở phải lớn hơn 0.")

        cls.base_salary_rate = new_rate


class Lecturer(BaseEmployee):
    def __init__(self, employee_code, full_name, teaching_slots=0):
        super().__init__(employee_code, full_name)
        self.teaching_slots = teaching_slots

    def calculate_salary(self):
        return (self.working_hours * self.base_salary_rate) + (self.teaching_slots * 500_000)

    def update_kpi(self, progress):
        if progress <= 0:
            raise ValueError("Số liệu cập nhật hiệu suất không được nhỏ hơn hoặc bằng 0")

        return f"Đạt {progress}% KPI."

    def conduct_class(self):
        self.teaching_slots += 1
        self.add_working_hours(2)


class AdmissionStaff(BaseEmployee):
    def __init__(self, employee_code, full_name, revenue_generated=0, kpi_target=100_000_000):
        super().__init__(employee_code, full_name)
        self.revenue_generated = revenue_generated
        self.kpi_target = kpi_target

    def calculate_salary(self):
        return (self.working_hours * self.base_salary_rate) + (self.revenue_generated * 0.05)

    def update_kpi(self, progress):
        if progress <= 0:
            raise ValueError("Số liệu cập nhật hiệu suất không được nhỏ hơn hoặc bằng 0")

        self.revenue_generated += progress


class HybridManager(Lecturer, AdmissionStaff):
    def __init__(
        self,
        employee_code,
        full_name,
        teaching_slots=0,
        revenue_generated=0,
        kpi_target=100_000_000,
    ):
        BaseEmployee.__init__(self, employee_code, full_name)
        self.teaching_slots = teaching_slots
        self.revenue_generated = revenue_generated
        self.kpi_target = kpi_target

    def calculate_salary(self):
        base_salary = self.working_hours * self.base_salary_rate
        teaching_bonus = self.teaching_slots * 500_000
        revenue_bonus = self.revenue_generated * 0.05
        return base_salary + teaching_bonus + revenue_bonus

    def update_kpi(self, progress):
        if progress <= 0:
            raise ValueError("Số liệu cập nhật hiệu suất không được nhỏ hơn hoặc bằng 0")

        self.revenue_generated += progress


class VietcombankCorporateService:
    def transfer_salary(self, employee, amount):
        print("[Hệ thống VCB Corporate]: Đang kết nối tới cổng chi trả Rikkei...")
        print("Xác thực đối tác bằng Duck Typing thành công!")
        print(
            f"Ngân hàng đối tác đã giải ngân thành công số tiền: "
            f"{amount:,.0f} VND tới nhân sự {employee.employee_code}."
        )


class TechcombankCorporateService:
    def transfer_salary(self, employee, amount):
        print("[Hệ thống TCB Corporate]: Đang kết nối tới cổng chi trả Rikkei...")
        print("Xác thực đối tác bằng Duck Typing thành công!")
        print(
            f"Ngân hàng đối tác đã giải ngân thành công số tiền: "
            f"{amount:,.0f} VND tới nhân sự {employee.employee_code}."
        )


def execute_payroll(payment_service, employee, amount):
    try:
        payment_service.transfer_salary(employee, amount)
    except AttributeError:
        print("Cổng dịch vụ ngân hàng doanh nghiệp không hợp lệ hoặc chưa được liên kết liên thông kỹ thuật")


def read_int(prompt):
    while True:
        try:
            return int(input(prompt).strip())
        except ValueError:
            print("Vui lòng nhập số nguyên hợp lệ.")


def read_float(prompt):
    while True:
        try:
            return float(input(prompt).strip())
        except ValueError:
            print("Vui lòng nhập số hợp lệ.")


def choose_employee(employees):
    if not employees:
        print("Danh sách nhân sự đang trống.")
        return None

    for index, employee in enumerate(employees, start=1):
        print(
            f"{index}. {employee.employee_code} - {employee.full_name} "
            f"({employee.__class__.__name__}, {employee.working_hours} giờ)"
        )

    choice = read_int("Chọn nhân sự: ")

    if choice < 1 or choice > len(employees):
        print("Lựa chọn nhân sự không hợp lệ.")
        return None

    return employees[choice - 1]


def hire_employee(employees):
    print("--- CHỌN LOẠI NHÂN SỰ KHỞI TẠO ---")
    print("1. Lecturer (Giảng viên chuyên trách)")
    print("2. Admission Staff (Nhân viên Tuyển sinh)")
    print("3. Hybrid Manager (Quản lý kiêm Giảng dạy)")

    employee_type = input("Chọn loại nhân sự (1-3): ").strip()
    employee_code = input("Nhập mã nhân sự 10 ký tự: ").strip()
    full_name = input("Nhập họ và tên: ")

    try:
        if employee_type == "1":
            employee = Lecturer(employee_code, full_name)
            print("Tuyển dụng Giảng viên thành công!")
        elif employee_type == "2":
            employee = AdmissionStaff(employee_code, full_name)
            print("Tuyển dụng Nhân viên Tuyển sinh thành công!")
        elif employee_type == "3":
            employee = HybridManager(employee_code, full_name)
            print("Tuyển dụng Hybrid Manager thành công!")
        else:
            print("Loại nhân sự không hợp lệ.")
            return None

        employees.append(employee)
        print(f"Tên nhân sự: {employee.full_name}")
        return employee

    except ValueError as error:
        print(error)
        return None


def show_employee_info(employee):
    if employee is None:
        print("Chưa có nhân sự hiện tại.")
        return

    print("--- THÔNG TIN NHÂN SỰ HIỆN TẠI ---")
    print(f"Loại nhân sự: {employee.__class__.__name__}")
    print(f"Tổ chức: {employee.company_name}")
    print(f"Mã nhân sự: {employee.employee_code}")
    print(f"Họ và tên: {employee.full_name}")
    print(f"Số giờ làm việc: {employee.working_hours} giờ")

    if hasattr(employee, "teaching_slots"):
        print(f"Số ca đã dạy: {employee.teaching_slots} ca")

    if hasattr(employee, "revenue_generated"):
        print(f"Doanh số mang về: {employee.revenue_generated:,.0f} VND")

    print("MRO:", " -> ".join(cls.__name__ for cls in employee.__class__.mro()))


def update_employee_kpi(employee):
    if employee is None:
        print("Chưa có nhân sự hiện tại.")
        return

    print("--- GHI NHẬN CÔNG NHẬT & HIỆU SUẤT ---")
    print("1. Ghi nhận tham gia đứng lớp")
    print("2. Cập nhật tiến độ KPI / Doanh số")

    choice = input("Chọn tác vụ (1-2): ").strip()

    try:
        if choice == "1":
            if not hasattr(employee, "conduct_class"):
                print("Nhân sự này không có nghiệp vụ đứng lớp.")
                return

            employee.conduct_class()
            print("Ghi nhận thành công! Thầy/Cô đã hoàn thành thêm 1 ca dạy.")
            print(f"Số ca dạy hiện tại: {employee.teaching_slots} ca.")
            print("Số giờ làm việc tích lũy: +2 giờ.")

        elif choice == "2":
            progress = read_float("Nhập giá trị KPI / doanh số mới: ")
            result = employee.update_kpi(progress)

            print("Cập nhật KPI thành công!")

            if result is not None:
                print(result)

            if hasattr(employee, "revenue_generated"):
                print(f"Doanh số tích lũy mới: {employee.revenue_generated:,.0f} VND.")
        else:
            print("Lựa chọn không hợp lệ.")

    except ValueError as error:
        print(error)


def show_salary_detail(employee):
    if employee is None:
        print("Chưa có nhân sự hiện tại.")
        return

    base_salary = employee.working_hours * employee.base_salary_rate
    total_salary = employee.calculate_salary()
    bonus = total_salary - base_salary

    print("--- CHI TIẾT QUỸ LƯƠNG NHÂN SỰ ---")
    print(f"Nhân sự: {employee.full_name} (Loại: {employee.__class__.__name__})")
    print(f"Mức lương cơ sở hệ thống: {employee.base_salary_rate:,.0f} VND")
    print(f"Số giờ làm việc tích lũy: {employee.working_hours} giờ")
    print(f"Lương cứng tính theo giờ: {base_salary:,.0f} VND")
    print(f"Phụ cấp ca dạy + Hoa hồng tuyển sinh tích hợp: {bonus:,.0f} VND")
    print(f"Tổng lương thực nhận tháng này: {total_salary:,.0f} VND")


def compare_and_merge_hours(employees, current_employee):
    if current_employee is None:
        print("Chưa có nhân sự hiện tại.")
        return

    if len(employees) < 2:
        print("Cần ít nhất 2 nhân sự để so sánh.")
        return

    print("--- ĐỒNG BỘ & SO SÁNH GIỜ CÔNG (OPERATOR OVERLOADING) ---")
    print(
        f"Nhân sự hiện tại (A): {current_employee.full_name} "
        f"(Giờ công: {current_employee.working_hours} giờ)"
    )

    other_employee = choose_employee(employees)

    if other_employee is None:
        return

    if other_employee is current_employee:
        print("Vui lòng chọn nhân sự khác với nhân sự hiện tại.")
        return

    try:
        if current_employee < other_employee:
            print("[Kết quả So sánh (__lt__)]: Giờ công cống hiến của nhân sự A ÍT HƠN nhân sự B.")
        else:
            print("[Kết quả So sánh (__lt__)]: Giờ công cống hiến của nhân sự A KHÔNG ÍT HƠN nhân sự B.")

        print(
            f"[Kết quả Tổng hợp (__add__)]: Tổng số giờ làm việc của cả 2 nhân sự là: "
            f"{current_employee + other_employee} giờ."
        )

    except TypeError:
        print("Không thể cộng hoặc so sánh với kiểu dữ liệu không hợp lệ.")


def pay_salary(employee):
    if employee is None:
        print("Chưa có nhân sự hiện tại.")
        return

    print("--- CHI TRẢ LƯƠNG QUA CỔNG ĐỐI TÁC TRUNG GIAN ---")
    print("1. Chi trả qua tài khoản Doanh nghiệp Vietcombank")
    print("2. Chi trả qua tài khoản Doanh nghiệp Techcombank")

    choice = input("Chọn cổng ngân hàng (1-2): ").strip()
    amount = read_float("Nhập số tiền giải ngân: ")

    if amount <= 0:
        print("Số tiền giải ngân phải lớn hơn 0.")
        return

    if choice == "1":
        service = VietcombankCorporateService()
    elif choice == "2":
        service = TechcombankCorporateService()
    else:
        print("Cổng ngân hàng không hợp lệ.")
        return

    execute_payroll(service, employee, amount)


def main():
    employees = []
    current_employee = None

    while True:
        print(
            """
===== RIKKEI EDUCATION HR SIMULATOR PRO =====
1. Tuyển dụng nhân sự mới (Chọn loại hợp đồng nhân sự)
2. Xem thông tin & Kiểm tra thứ tự kế thừa (MRO)
3. Ghi nhận công nhật & Cập nhật KPI (Tính đa hình)
4. Tổng hợp quỹ lương và ngân sách chi trả
5. Kiểm tra gộp giờ làm việc & So sánh hiệu suất (Overloading)
6. Giải ngân lương qua Cổng thanh toán đối tác (Duck Typing)
7. Thoát chương trình
==============================================
"""
        )

        choice = input("Chọn chức năng (1-7): ").strip()

        if choice == "1":
            new_employee = hire_employee(employees)

            if new_employee is not None:
                current_employee = new_employee

        elif choice == "2":
            show_employee_info(current_employee)

        elif choice == "3":
            update_employee_kpi(current_employee)

        elif choice == "4":
            show_salary_detail(current_employee)

        elif choice == "5":
            compare_and_merge_hours(employees, current_employee)

        elif choice == "6":
            pay_salary(current_employee)

        elif choice == "7":
            print("Cảm ơn đã sử dụng hệ thống Quản lý Nhân sự Rikkei Education Pro!")
            break

        else:
            print("Vui lòng chọn từ 1 đến 7.")


if __name__ == "__main__":
    main()