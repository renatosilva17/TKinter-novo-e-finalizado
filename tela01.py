import tkinter as tk

window = tk.Tk()
window.title("Tela 01")
window.geometry("1920x1080")
window.config(bg="white")

image = tk.PhotoImage(master=window, file="imagem1.png")

label = tk.Label(window, image=image, bg="white")
label.place(relx=0.5, rely=0.17, anchor="center")

# --- Campo E-mail com placeholder ---
email = tk.Entry(window, font=("Arial", 11), fg="#777777", bg="#eeeeee", relief="solid", bd=1)
email.insert(0, "e-mail")
email.place(relx=0.5, rely=0.42, anchor="center", width=550, height=50)

def ao_entrar_email(event):
    if email.get() == "e-mail":
        email.delete(0, tk.END)
        email.config(fg="black")

def ao_sair_email(event):
    if email.get().strip() == "":
        email.delete(0, tk.END)
        email.insert(0, "e-mail")
        email.config(fg="#777777")

email.bind("<FocusIn>", ao_entrar_email)
email.bind("<FocusOut>", ao_sair_email)

# --- Campo Senha com placeholder e ocultar caracteres ---
senha = tk.Entry(window, font=("Arial", 11), fg="#777777", bg="#eeeeee", relief="solid", bd=1)
senha.insert(0, "senha")
senha.place(relx=0.5, rely=0.50, anchor="center", width=550, height=50)

senha_visivel = False

def ao_entrar_senha(event):
    if senha.get() == "senha":
        senha.delete(0, tk.END)
        senha.config(fg="black")
        if not senha_visivel:
            senha.config(show="*")

def ao_sair_senha(event):
    if senha.get().strip() == "":
        senha.config(show="")  # Remove o "*" para o placeholder "senha" ficar legível
        senha.delete(0, tk.END)
        senha.insert(0, "senha")
        senha.config(fg="#777777")

senha.bind("<FocusIn>", ao_entrar_senha)
senha.bind("<FocusOut>", ao_sair_senha)

# --- Botão para alternar mostrar / esconder senha ---
def alternar_senha():
    global senha_visivel
    senha_visivel = not senha_visivel

    if senha_visivel:
        senha.config(show="")
        botao_olho.config(text="Ocultar")
    else:
        botao_olho.config(text="Mostrar")
        if senha.get() != "senha":
            senha.config(show="*")

botao_olho = tk.Button(
    window,
    text="Mostrar",
    font=("Arial", 9, "bold"),
    fg="#2a8fc4",
    bg="#eeeeee",
    bd=0,
    activebackground="#eeeeee",
    command=alternar_senha
)
botao_olho.place(relx=0.5, rely=0.50, x=240, anchor="center")

botao_acessar = tk.Button(window, text="ACESSAR", font=("Arial", 11, "bold"), fg="white", bg="#2a8fc4", relief="raised", bd=1)
botao_acessar.place(relx=0.5, rely=0.65, anchor="center", width=550, height=60)

botao_primeiro_acesso = tk.Button(window, text="PRIMEIRO ACESSO", font=("Arial", 10, "bold"), fg="#2a8fc4", bg="white", bd=0)
botao_primeiro_acesso.place(relx=0.5, rely=0.77, anchor="center")

window.mainloop()