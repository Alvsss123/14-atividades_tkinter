import tkinter as tk


janela = tk.Tk()
janela.title("-=-=-=-=Rótulo=-=-=-=-")
janela.geometry("400x300")

rotulo = tk.Label(
    janela,
    text="Texto Personalizado",
    font=("Arial", 20),
    fg="blue"
)


rotulo.pack(pady=20)


janela.mainloop()
