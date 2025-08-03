import random
import string
import tkinter as tk

def generate_password(length=12):
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choices(characters, k=length))
    return password

def on_generate():
    pwd = generate_password()
    password_var.set(pwd)

def on_copy():  
    root.clipboard_clear() 
    root.clipboard_append(password_var.get()) 

if __name__ == "__main__":
    root = tk.Tk()
    root.title("Password Generator")
    root.configure(bg="black")  

    password_var = tk.StringVar()

    tk.Label(root, text="Your unique and secure password!",
             bg="black", fg="white", font=("Times New Roman", 12)).pack(pady=10) 

    tk.Entry(root, textvariable=password_var, width=30,
             font=("Times New Roman", 14), bg="#1a237e", fg="white", insertbackground="white").pack(pady=5) 

    tk.Button(root, text="Generate Password", command=on_generate,
              bg="#1a237e", fg="white", activebackground="#283593", activeforeground="white").pack(pady=10)  

    tk.Button(root, text="Copy", command=on_copy,
              bg="#1a237e", fg="white", activebackground="#283593", activeforeground="white").pack(pady=5)   

    tk.Button(root, text="Exit", command=root.destroy,
              bg="#1a237e", fg="white", activebackground="#283593", activeforeground="white").pack(pady=5) 

    root.mainloop()





