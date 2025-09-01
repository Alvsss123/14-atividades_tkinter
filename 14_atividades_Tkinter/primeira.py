import tkinter as tk 

root = tk.Tk()
root.title("Tkinter")
root.geometry("400x400")

rotulo = tk.Label(root, text="Bem vindo ao curso de desenvolvimento de desktop!", font=("Arial", 12))
rotulo.pack(pady=20)

root.mainloop()