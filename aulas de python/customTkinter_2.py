import customtkinter as ctk

ctk.set_appearance_mode("System")
ctk.set_default_color_theme("blue")

window = ctk.CTk()
window.title("Chaleira")
window.geometry("2390x1250")
window.resizable(width=False, height=False)

def button_pressed():
    print("Chaleira é fogo")

button1 = ctk.CTkButton(window, text="chaleira é fogo?", command=button_pressed)
button1.pack(pady=20)


label1 = ctk.CTkLabel(window, text="chaleiras são fire")
label1.place(x = 1195, y= 625, anchor=ctk.CENTER)

window.mainloop()