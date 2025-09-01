import tkinter as tk


def calcular_soma():
    try:
        num1 = float(entrada1.get())
        num2 = float(entrada2.get())
        soma = num1 + num2
        resultado_label.config(text=f"Soma: {soma}")
    except ValueError:
        resultado_label.config(text="Digite números válidos.")


janela = tk.Tk()
janela.title("=-=-=-Calculadora-=-=-=")
janela.geometry("300x200")


entrada1 = tk.Entry(janela)
entrada1.pack(pady=5)


entrada2 = tk.Entry(janela)
entrada2.pack(pady=5)


botao = tk.Button(janela, text="Calcular", command=calcular_soma)
botao.pack(pady=10)


resultado_label = tk.Label(janela, text="Soma: ")
resultado_label.pack(pady=10)


janela.mainloop()