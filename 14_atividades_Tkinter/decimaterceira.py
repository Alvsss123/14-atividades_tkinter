import tkinter as tk

def salvar_compromisso():
    compromisso = entrada.get()
    if compromisso:
        lista.insert(tk.END, compromisso)
        entrada.delete(0, tk.END)


janela = tk.Tk()
janela.title("=-=-=-=-=-Agenda-=-=-=-=-=")


entrada = tk.Entry(janela, width=40, font=("Arial", 14))
entrada.pack(pady=10)


botao_salvar = tk.Button(janela, text="Salvar", command=salvar_compromisso, font=("Arial", 12))
botao_salvar.pack(pady=5)


lista = tk.Listbox(janela, width=50, height=10, font=("Arial", 12))
lista.pack(pady=10)


janela.mainloop()