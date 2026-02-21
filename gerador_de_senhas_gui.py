import requests
import re
import tkinter as tk
from tkinter import messagebox

def gerar_senha(tamanho):
    try:
        api_senha = requests.get(f"https://api.genratr.com/?length={tamanho}&uppercase&numbers&special", timeout=8)
        return api_senha.json()["password"]
    except Exception as e:
        messagebox.showerror("Erro", f"Não foi possível gerar a senha:\n{e}")
        return None

def verificar_forca(gerar):
    tem_simbolo = bool(re.search(r'[^a-zA-Z0-9]', gerar))
    return "✅ Forte" if tem_simbolo else "❌ Fraca"

def gerar():
    tamanho = entry_tamanho.get()
    if not tamanho.isdigit():
        messagebox.showwarning("Aviso", "Digite um número válido!")
        return
    senha = gerar_senha(tamanho)
    if senha is None:
        return
    forca = verificar_forca(senha)
    label_senha.config(text=senha)
    label_forca.config(text=forca)

janela = tk.Tk()
janela.title("Gerador de Senhas")
janela.geometry("400x260")
janela.configure(bg="#1e1e2e")
janela.resizable(False, False)

tk.Label(janela, text="🔐 Gerador de Senhas", bg="#1e1e2e", fg="white", font=("Arial", 14, "bold")).pack(pady=15)

tk.Label(janela, text="Tamanho da senha:", bg="#1e1e2e", fg="#cdd6f4", font=("Arial", 11)).pack()
entry_tamanho = tk.Entry(janela, font=("Arial", 12), width=10, justify="center", bg="#313244", fg="white", insertbackground="white", bd=0)
entry_tamanho.insert(0, "16")
entry_tamanho.pack(pady=6)

tk.Button(janela, text="Gerar", command=gerar, bg="#89b4fa", fg="#1e1e2e",
          font=("Arial", 11, "bold"), relief="flat", padx=20, pady=6).pack(pady=10)

label_senha = tk.Label(janela, text="", bg="#1e1e2e", fg="#a6e3a1", font=("Courier", 13, "bold"))
label_senha.pack()

label_forca = tk.Label(janela, text="", bg="#1e1e2e", fg="#f38ba8", font=("Arial", 11))
label_forca.pack(pady=5)

janela.mainloop()