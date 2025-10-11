import tkinter as tk
from tkinter import messagebox

class EmployeeApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Thêm nhân viên mới")

        # Nhập tên nhân viên
        tk.Label(root, text="Tên nhân viên:").grid(row=0, column=0, padx=10, pady=5, sticky="w")
        self.name_entry = tk.Entry(root, width=30)
        self.name_entry.grid(row=0, column=1, padx=10, pady=5)

        # Nhập tuổi
        tk.Label(root, text="Tuổi:").grid(row=1, column=0, padx=10, pady=5, sticky="w")
        self.age_entry = tk.Entry(root, width=30)
        self.age_entry.grid(row=1, column=1, padx=10, pady=5)

        # Nhập chức vụ
        tk.Label(root, text="Chức vụ:").grid(row=2, column=0, padx=10, pady=5, sticky="w")
        self.position_entry = tk.Entry(root, width=30)
        self.position_entry.grid(row=2, column=1, padx=10, pady=5)

        # Nút thêm nhân viên
        tk.Button(root, text="Thêm nhân viên", command=self.add_employee).grid(row=3, column=1, pady=10)

        # Danh sách nhân viên
        self.employee_list = tk.Listbox(root, width=50)
        self.employee_list.grid(row=4, column=0, columnspan=2, padx=10, pady=5)

    def add_employee(self):
        name = self.name_entry.get()
        age = self.age_entry.get()
        position = self.position_entry.get()

        if not name or not age or not position:
            messagebox.showwarning("Thiếu thông tin", "Vui lòng nhập đầy đủ thông tin nhân viên.")
            return

        try:
            age_int = int(age)
        except ValueError:
            messagebox.showerror("Lỗi", "Tuổi phải là số nguyên.")
            return

        info = f"{name} - {age_int} tuổi - {position}"
        self.employee_list.insert(tk.END, info)

        # Xóa dữ liệu sau khi thêm
        self.name_entry.delete(0, tk.END)
        self.age_entry.delete(0, tk.END)
        self.position_entry.delete(0, tk.END)

if __name__ == "__main__":
    root = tk.Tk()
    app = EmployeeApp(root)
    root.mainloop()
