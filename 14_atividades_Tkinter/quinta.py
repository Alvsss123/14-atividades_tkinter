import tkinter as tk

def mostrar_nome():
    nome = entrada.get()
    rotulo_resultado.config(text=f"Olá, {nome}!")


janela = tk.Tk()
janela.title("=-=-=-=Saudação=-=-=-=")


entrada = tk.Entry(janela, font=("Arial", 14), width=30)
entrada.pack(pady=10)


botao_enviar = tk.Button(janela, text="Enviar", command=mostrar_nome, font=("Arial", 12))
botao_enviar.pack(pady=5)


rotulo_resultado = tk.Label(janela, text="", font=("Arial", 14), fg="black")
rotulo_resultado.pack(pady=10)


janela.mainloop()