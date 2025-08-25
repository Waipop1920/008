import tkinter as tk

name = "นายไวภพ เพ็ญพันธ์นาค"
grade = "ม.5/8"
number = "เลขที่ 5"

root = tk.Tk()
root.title("แสดงข้อมูลนักเรียน")
root.geometry("300x200")

output_label = tk.Label(root, text="", font=("Arial", 14), justify="left")
output_label.pack(pady=20)

def show_info():
    info = f"ชื่อ: {name}\nชั้น: {grade}\nเลขที่: {number}"
    output_label.config(text=info)

show_button = tk.Button(root, text="แสดงข้อมูล", command=show_info, font=("Arial", 12))
show_button.pack()

root.mainloop()
