import tkinter as tk
from tkinter import filedialog, messagebox


def criar_tela_editar_consulta(parent, on_voltar=None):
    frame = tk.Frame(parent, bg="white")

    try:
        frame.img_logo = tk.PhotoImage(master=frame, file="imagem1.png").subsample(4, 4)
        tk.Label(frame, image=frame.img_logo, bg="white").place(relx=0.95, rely=0.08, anchor="e")
    except tk.TclError:
        pass

    # --- Topo: Avatar + "BEM VINDO JUAN" + Sino ---
    topo = tk.Frame(frame, bg="white")
    topo.place(relx=0.08, rely=0.08, anchor="w")

    tk.Label(
        topo,
        text="👤",
        font=("Arial", 22),
        fg="#2a8fc4",
        bg="#e6f4fb",
        width=2,
        height=1,
    ).pack(side="left", padx=(0, 10))

    tk.Label(
        topo,
        text="BEM VINDO JUAN",
        font=("Arial", 9, "bold"),
        fg="#2a8fc4",
        bg="#d9effa",
        padx=14,
        pady=6,
    ).pack(side="left", padx=(0, 14))

    tk.Label(
        topo,
        text="🔔",
        font=("Arial", 16),
        fg="#2a8fc4",
        bg="white",
    ).pack(side="left")

    # --- Linha do botão Voltar + Título EDITAR CONSULTA ---
    tk.Button(
        frame,
        text="←  Voltar",
        font=("Arial", 11),
        fg="#2a8fc4",
        bg="white",
        activebackground="white",
        activeforeground="#1b6b94",
        bd=0,
        cursor="hand2",
        command=on_voltar,
    ).place(relx=0.14, rely=0.20, anchor="w")

    tk.Label(
        frame,
        text="EDITAR CONSULTA",
        font=("Arial", 18, "bold"),
        fg="#2a8fc4",
        bg="white",
    ).place(relx=0.5, rely=0.20, anchor="center")

    # Helper para criar caixas com borda arredondada simulada em Canvas
    def criar_caixa(x_center, rel_y, largura, altura=46, bg_fill="#f7fbfd", border_color="#9fd3ec"):
        canvas = tk.Canvas(
            frame,
            width=largura,
            height=altura,
            bg="white",
            highlightthickness=0,
        )
        canvas.place(relx=0.5, rely=rel_y, x=x_center, anchor="center")

        r = 12  # raio dos cantos
        x1, y1, x2, y2 = 2, 2, largura - 2, altura - 2
        pontos = [
            x1 + r, y1,
            x2 - r, y1,
            x2, y1,
            x2, y1 + r,
            x2, y2 - r,
            x2, y2,
            x2 - r, y2,
            x1 + r, y2,
            x1, y2,
            x1, y2 - r,
            x1, y1 + r,
            x1, y1,
        ]
        canvas.create_polygon(pontos, smooth=True, fill=bg_fill, outline=border_color, width=1.5)
        return canvas

    largura_total = 460
    espaco_meio = 12
    largura_data = 92
    largura_paciente = largura_total - largura_data - espaco_meio
    x_paciente = -(largura_data + espaco_meio) / 2
    x_data = (largura_paciente + espaco_meio) / 2

    # --- 1. Paciente (bloqueado) + Data (12/09) ---
    criar_caixa(x_paciente, 0.30, largura_paciente)
    tk.Label(
        frame,
        text="João Silva",
        font=("Arial", 10),
        fg="#5a7d95",
        bg="#f7fbfd",
    ).place(relx=0.5, rely=0.30, x=x_paciente - largura_paciente / 2 + 16, anchor="w")

    tk.Label(
        frame,
        text="🔒",
        font=("Arial", 10),
        fg="#7ec4e6",
        bg="#f7fbfd",
    ).place(relx=0.5, rely=0.30, x=x_paciente + largura_paciente / 2 - 18, anchor="center")

    criar_caixa(x_data, 0.30, largura_data)
    tk.Label(
        frame,
        text="12/09",
        font=("Arial", 10),
        fg="#5a7d95",
        bg="#f7fbfd",
    ).place(relx=0.5, rely=0.30, x=x_data, anchor="center")

    # --- 2. Morada / Local (bloqueado) ---
    criar_caixa(0, 0.39, largura_total)
    tk.Label(
        frame,
        text="83145 Maggie Plaza Suite 204 - Lawton, IA / 71846",
        font=("Arial", 10),
        fg="#5a7d95",
        bg="#f7fbfd",
    ).place(relx=0.5, rely=0.39, x=-largura_total / 2 + 16, anchor="w")

    tk.Label(
        frame,
        text="🔒",
        font=("Arial", 10),
        fg="#7ec4e6",
        bg="#f7fbfd",
    ).place(relx=0.5, rely=0.39, x=largura_total / 2 - 18, anchor="center")

    # --- 3. Preparação / Observação (editável) ---
    criar_caixa(0, 0.48, largura_total)
    entry_obs = tk.Entry(
        frame,
        font=("Arial", 10),
        fg="#5a7d95",
        bg="#f7fbfd",
        relief="flat",
        bd=0,
        highlightthickness=0,
    )
    entry_obs.insert(0, "Jejum de 12 horas")
    entry_obs.place(relx=0.5, rely=0.48, x=0, anchor="center", width=largura_total - 32, height=32)

    # --- 4. Médico (bloqueado) ---
    criar_caixa(0, 0.57, largura_total)
    tk.Label(
        frame,
        text="Dr. Carlos Santos",
        font=("Arial", 10),
        fg="#5a7d95",
        bg="#f7fbfd",
    ).place(relx=0.5, rely=0.57, x=0, anchor="center")

    tk.Label(
        frame,
        text="🔒",
        font=("Arial", 10),
        fg="#7ec4e6",
        bg="#f7fbfd",
    ).place(relx=0.5, rely=0.57, x=largura_total / 2 - 18, anchor="center")

    # --- 5. Anexo ---
    criar_caixa(0, 0.66, largura_total, bg_fill="white", border_color="#38a3d8")
    frame.ficheiro_anexo = None

    def escolher_anexo():
        caminho = filedialog.askopenfilename(title="Selecionar anexo")
        if caminho:
            frame.ficheiro_anexo = caminho
            nome = caminho.split("/")[-1].split("\\")[-1]
            lbl_anexo.config(text=nome)

    lbl_anexo = tk.Button(
        frame,
        text="Anexo",
        font=("Arial", 10),
        fg="#2a8fc4",
        bg="white",
        activebackground="white",
        activeforeground="#1b6b94",
        bd=0,
        cursor="hand2",
        command=escolher_anexo,
    )
    lbl_anexo.place(relx=0.5, rely=0.66, x=0, anchor="center")

    tk.Button(
        frame,
        text="☁",
        font=("Arial", 13),
        fg="#38a3d8",
        bg="white",
        activebackground="white",
        bd=0,
        cursor="hand2",
        command=escolher_anexo,
    ).place(relx=0.5, rely=0.66, x=largura_total / 2 - 22, anchor="center")

    # --- 6. Botão EDITAR ---
    def guardar_alteracoes():
        messagebox.showinfo(
            "Editar Consulta",
            f"Observação: {entry_obs.get()}\nAnexo: {frame.ficheiro_anexo or 'Nenhum'}",
        )

    criar_caixa(0, 0.75, largura_total, bg_fill="#dcf2fc", border_color="#dcf2fc")
    tk.Button(
        frame,
        text="EDITAR",
        font=("Arial", 10, "bold"),
        fg="#2a8fc4",
        bg="#dcf2fc",
        activebackground="#c7e8f8",
        activeforeground="#1b6b94",
        bd=0,
        cursor="hand2",
        command=guardar_alteracoes,
    ).place(relx=0.5, rely=0.75, x=0, anchor="center", width=largura_total - 10, height=38)

    return frame


if __name__ == "__main__":
    root = tk.Tk()
    root.title("Editar Consulta")
    root.geometry("1280x720")
    root.config(bg="white")

    tela = criar_tela_editar_consulta(root)
    tela.pack(fill="both", expand=True)

    root.mainloop()