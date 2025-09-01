
import tkinter as tk


janela = tk.Tk()
janela.title("=-=-=-=-Cliques-=-=-=-=")
janela.geometry("400x300")
janela.configure(bg="light blue")


contador = 0 


label_numero = tk.Label(janela, text=f"Número: {contador}", font=("Arial", 16))
label_numero.pack(pady=10)
label_numero.configure(bg="light blue")


def aumentar():
    global contador
    contador += 1 
    label_numero.config(text=f"Número: {contador}")


rotulo = tk.Label(janela, text="Clique no botão para o numero aumentar.")
rotulo.pack(pady=10)
rotulo.configure(bg="light blue")


botao = tk.Button(janela, text="Clique aqui", command=aumentar)
botao.pack(pady=10)
botao.configure(bg="light blue")

janela.mainloop()