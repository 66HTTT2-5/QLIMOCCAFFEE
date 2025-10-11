import tkinter as tk
from tkinter import messagebox

class EmployeeSalaryApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Quản lý nhân viên & tính lương")

        # Tên nhân viên
        tk.Label(root, text="Tên nhân viên:").grid(row=0, column=0, padx=10, pady=5, sticky="w")
        self.name_entry = tk.Entry(root, width=30)
        self.name_entry.grid(row=0, column=1, padx=10, pady=5)

        # Mã nhân viên
        tk.Label(root, text="Mã nhân viên:").grid(row=1, column=0, padx=10, pady=5, sticky="w")
        self.id_entry = tk.Entry(root, width=30)
        self.id_entry.grid(row=1, column=1, padx=10, pady=5)

        # Chức vụ
        tk.Label(root, text="Chức vụ:").grid(row=2, column=0, padx=10, pady=5, sticky="w")
        self.position_entry = tk.Entry(root, width=30)
        self.position_entry.grid(row=2, column=1, padx=10, pady=5)

        # Số giờ làm việc
        tk.Label(root, text="Số giờ làm việc:").grid(row=3, column=0, padx=10, pady=5, sticky="w")
        self.hours_entry = tk.Entry(root, width=30)
        self.hours_entry.grid(row=3, column=1, padx=10, pady=5)

        # Lương mỗi giờ
        tk.Label(root, text="Lương mỗi giờ (VNĐ):").grid(row=4, column=0, padx=10, pady=5, sticky="w")
        self.hourly_entry = tk.Entry(root, width=30)
        self.hourly_entry.grid(row=4, column=1, padx=10, pady=5)

        # Tiền thưởng
        tk.Label(root, text="Tiền thưởng (VNĐ):").grid(row=5, column=0, padx=10, pady=5, sticky="w")
        self.bonus_entry = tk.Entry(root, width=30)
        self.bonus_entry.grid(row=5, column=1, padx=10, pady=5)

        # Tiền phạt
        tk.Label(root, text="Tiền phạt (VNĐ):").grid(row=6, column=0, padx=10, pady=5, sticky="w")
        self.penalty_entry = tk.Entry(root, width=30)
        self.penalty_entry.grid(row=6, column=1, padx=10, pady=5)

        # Nút thêm nhân viên
        tk.Button(root, text="Thêm nhân viên", command=self.add_employee).grid(row=7, column=1, pady=10)

        # Danh sách nhân viên
        self.employee_list = tk.Listbox(root, width=100)
        self.employee_list.grid(row=8, column=0, columnspan=2, padx=10, pady=5)

        # Nút tính tổng lương
        tk.Button(root, text="Tính tổng lương tất cả", command=self.calculate_total_salary).grid(row=9, column=1, pady=10)

        # Danh sách lưu tổng tiền từng nhân viên
        self.total_salaries = []

    def add_employee(self):
        name = self.name_entry.get()
        emp_id = self.id_entry.get()
        position = self.position_entry.get()
        hours = self.hours_entry.get()
        hourly = self.hourly_entry.get()
        bonus = self.bonus_entry.get()
        penalty = self.penalty_entry.get()

        if not all([name, emp_id, position, hours, hourly, bonus, penalty]):
            messagebox.showwarning("Thiếu thông tin", "Vui lòng nhập đầy đủ thông tin.")
            return

        try:
            hours = float(hours)
            hourly = float(hourly)
            bonus = float(bonus)
            penalty = float(penalty)
            salary = hours * hourly
            total = salary + bonus - penalty
        except ValueError:
            messagebox.showerror("Lỗi", "Các giá trị số phải là số hợp lệ.")
            return

        info = (
            f"Mã: {emp_id} | Tên: {name} | Chức vụ: {position} | "
            f"Giờ: {hours} | Lương/giờ: {hourly:,.0f} VNĐ | "
            f"Thưởng: {bonus:,.0f} VNĐ | Phạt: {penalty:,.0f} VNĐ | "
            f"Tổng: {total:,.0f} VNĐ"
        )
        self.employee_list.insert(tk.END, info)
        self.total_salaries.append(total)

        # Xóa dữ liệu sau khi thêm
        for entry in [self.name_entry, self.id_entry, self.position_entry,
                      self.hours_entry, self.hourly_entry, self.bonus_entry, self.penalty_entry]:
            entry.delete(0, tk.END)

    def calculate_total_salary(self):
        total_all = sum(self.total_salaries)
        messagebox.showinfo("Tổng lương", f"Tổng tiền phải trả cho tất cả nhân viên: {total_all:,.0f} VNĐ")

if __name__ == "__main__":
    root = tk.Tk()
    app = EmployeeSalaryApp(root)
    root.mainloop()
