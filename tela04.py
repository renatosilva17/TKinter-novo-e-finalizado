import tkinter as tk


def criar_tela_consultas(parent, on_voltar=None, on_editar=None):
    frame = tk.Frame(parent, bg="white")

    # Mantém referências de imagens para não sumirem da memória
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

    # --- Linha do botão Voltar + Título CONSULTAS ---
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
        text="CONSULTAS",
        font=("Arial", 18, "bold"),
        fg="#2a8fc4",
        bg="white",
    ).place(relx=0.5, rely=0.20, anchor="center")

    # --- Tabela ---
    tabela = tk.Frame(frame, bg="white")
    tabela.place(relx=0.5, rely=0.53, anchor="center", relwidth=0.78)

    colunas = ["Paciente", "Médico", "Data", "Local", "Ações"]
    for col, titulo in enumerate(colunas):
        tabela.grid_columnconfigure(col, weight=1)
        tk.Label(
            tabela,
            text=titulo,
            font=("Arial", 11, "bold"),
            fg="#2a8fc4",
            bg="white",
            pady=12,
        ).grid(row=0, column=col, sticky="nsew")

    # Linha divisória abaixo do cabeçalho
    tk.Frame(tabela, bg="#e6eef2", height=1).grid(
        row=1, column=0, columnspan=len(colunas), sticky="ew"
    )

    # 8 linhas de dados (com fundo alternado sutil)
    for idx in range(8):
        linha_bg = "#f4f9fc" if idx % 2 == 1 else "white"
        row_num = idx + 2

        for col, nome_col in enumerate(colunas):
            if nome_col == "Ações":
                tk.Button(
                    tabela,
                    text="Editar",
                    font=("Arial", 10),
                    fg="#2a8fc4",
                    bg=linha_bg,
                    activebackground=linha_bg,
                    activeforeground="#1b6b94",
                    bd=0,
                    cursor="hand2",
                    pady=10,
                    command=on_editar,
                ).grid(row=row_num, column=col, sticky="nsew")
            else:
                tk.Label(
                    tabela,
                    text="Lorem",
                    font=("Arial", 10),
                    fg="#2a8fc4",
                    bg=linha_bg,
                    pady=10,
                ).grid(row=row_num, column=col, sticky="nsew")

    # --- Paginação (1 2 3 4 5 6) ---
    paginacao = tk.Frame(frame, bg="white")
    paginacao.place(relx=0.5, rely=0.88, anchor="center")

    pagina_atual = 2
    for p in range(1, 7):
        ativa = (p == pagina_atual)
        tk.Label(
            paginacao,
            text=str(p),
            font=("Arial", 10, "bold" if ativa else "normal"),
            fg="white" if ativa else "#2a8fc4",
            bg="#2a8fc4" if ativa else "white",
            padx=7,
            pady=3,
        ).pack(side="left", padx=4)

    return frame


if __name__ == "__main__":
    root = tk.Tk()
    root.title("Consultas")
    root.geometry("1280x720")
    root.config(bg="white")

    tela = criar_tela_consultas(root)
    tela.pack(fill="both", expand=True)

    root.mainloop()