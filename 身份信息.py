import tkinter as tk
from tkinter import simpledialog

def get_input():
    root = tk.Tk()
    root.withdraw()
    
    name = simpledialog.askstring("输入姓名", "请输入您的姓名：")
    id_number = simpledialog.askstring("输入身份证号", "请输入您的身份证号：")
    
    if name and id_number:
        print(f"姓名： {name}, 身份证号： {id_number}")
    else:
        print("未输入有效信息")
    
    root.destroy()

if __name__ == "__main__":
    get_input()
