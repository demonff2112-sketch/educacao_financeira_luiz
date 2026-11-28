import tkinter as tk
from tkinter import messagebox

nomes_gastos = [
    "Aluguel (se morar de aluguel)",
    "Financiamento de imóvel (se houver)",
    "Alimentação (aproximado)",
    "Suprimentos / limpeza / casa",
    "Lazer",
    "Contas (água, luz, internet, etc.)",
    "Escola / faculdade",
]

entradas_gastos = []

opcoes_invest = {
    "acoes": {
        "VALE3": {
            "nome": "Vale",
            "valor": "R$ 58,19 em 26/11/26",
            "tipo": "Ação (mineração)",
            "pagamento": "Semestral",
            "variacao": "Oscilação moderada a alta (bom para acompanhar altas e baixas)",
        },
        "PETR4": {
            "nome": "Petrobras PN",
            "valor": "R$ 42,95 em 26/11/26",
            "tipo": "Ação (petróleo e gás)",
            "pagamento": "Trimestral",
            "variacao": "Volatilidade ligada ao petróleo e cenário econômico",
        },
        "ITUB4": {
            "nome": "Itaú Unibanco PN",
            "valor": "R$ 41,26 em 26/11/26",
            "tipo": "Ação (banco)",
            "pagamento": "Mensal / periódico",
            "variacao": "Oscilação moderada ao longo do ano",
        },
        "BBSE3": {
            "nome": "BB Seguridade",
            "valor": "R$ 37,47 em 26/11/26",
            "tipo": "Ação (seguros)",
            "pagamento": "Semestral",
            "variacao": "Variação mais tranquila em comparação com as ações mais voláteis",
        },
    },
    "fii": {
        "MXRF11": {
            "nome": "Maxi Renda",
            "valor": "R$ 8,60 em 26/11/26",
            "tipo": "FII (híbrido / papel)",
            "pagamento": "Mensal (dividendos)",
            "variacao": "Cota mais estável com foco em renda mensal",
        },
        "KNCR11": {
            "nome": "Kinea Rendimentos Imobiliários",
            "valor": "R$ 103,93 em 26/11/26",
            "tipo": "FII (papel / CRIs)",
            "pagamento": "Mensal (dividendos)",
            "variacao": "Baixa variação patrimonial em relação a fundos de tijolo",
        },
        "DEVA11": {
            "nome": "Devant Recebíveis",
            "valor": "R$ 13,30 em 26/11/26",
            "tipo": "FII (papel / recebíveis)",
            "pagamento": "Mensal (sujeito a oscilações)",
            "variacao": "Maior oscilação entre os FIIs listados",
        },
    },
    "renda_fixa": {
        "TESOURO_SELIC": {
            "nome": "Tesouro Selic",
            "valor": "A partir de ~R$ 150,00",
            "tipo": "Renda Fixa (título público)",
            "pagamento": "No resgate ou vencimento",
            "variacao": "Segurança alta e baixa volatilidade",
        },
        "CDB_100_CDI": {
            "nome": "CDB 100% do CDI",
            "valor": "A partir de R$ 1,00 / R$ 100,00",
            "tipo": "Renda Fixa (título bancário)",
            "pagamento": "No vencimento ou resgate",
            "variacao": "Previsibilidade e baixa oscilação",
        },
        "TESOURO_IPCA": {
            "nome": "Tesouro IPCA+",
            "valor": "A partir de ~R$ 30,00",
            "tipo": "Renda Fixa (IPCA + taxa fixa)",
            "pagamento": "No vencimento",
            "variacao": "Protege contra inflação; pode oscilar antes do vencimento",
        },
    },
}

var_check = {"acoes": {}, "fii": {}, "renda_fixa": {}}


def transformar_num(texto):
    texto_final = texto.strip().replace(",", ".")
    if texto_final == "":
        return 0.0
    return float(texto_final)


def analisar_saude_financeira(renda, total_gastos):
    sobra = renda - total_gastos

    if renda > 0:
        porcentagem_gastos = (total_gastos / renda) * 100
    else:
        porcentagem_gastos = 0.0

    if renda <= 0:
        situacao = "Renda não informada ou zerada"
        pode_investir = "Não"
        dica = "Preencha uma renda mensal maior que zero para avaliar."
    elif sobra > 0 and porcentagem_gastos <= 70:
        situacao = "Carteira saudável"
        pode_investir = "Sim"
        dica = "Você gasta menos do que recebe e tem total liberdade para começar a investir."
    elif sobra > 0:
        situacao = "Margem apertada (atenção)"
        pode_investir = "Sim, com cautela"
        dica = "Sobra dinheiro, mas os gastos passam de 70% da renda. Vale revisar alguns gastos."
    elif sobra == 0:
        situacao = "No limite, gasta o mesmo que recebe"
        pode_investir = "Não"
        dica = "Sua renda paga exatamente os seus gastos. Tente liberar mais espaço antes de investir."
    else:
        situacao = "Gastos maiores que a renda (déficit)"
        pode_investir = "Não"
        dica = "Você está gastando mais do que ganha. A prioridade é organizar as contas primeiro."

    return sobra, porcentagem_gastos, situacao, pode_investir, dica


def calcular():
    renda = transformar_num(entry_renda.get())

    total_gastos = 0.0
    for caixa in entradas_gastos:
        gastos = transformar_num(caixa.get())
        total_gastos = total_gastos + gastos

    sobra, porcentagem_gastos, situacao, pode_investir, dica = analisar_saude_financeira(renda, total_gastos)
    mensagem = (
        f"Situação: {situacao}\n"
        f"Renda mensal: R$ {renda:.2f}\n"
        f"Total de gastos: R$ {total_gastos:.2f} ({porcentagem_gastos:.1f}%)\n"
        f"Saldo do mês: R$ {sobra:.2f}\n"
        f"Você pode investir agora? {pode_investir}\n"
        f"Dica: {dica}"
    )

    label_resultado.config(text=mensagem)
    messagebox.showinfo("Resultado Financeiro", mensagem)


def mostrar_cada(escolha_cate):
    frame_acoes.grid_remove()
    frame_fii.grid_remove()
    frame_renda.grid_remove()
    if escolha_cate == "acoes":
        frame_acoes.grid(row=linha_frames, column=0, columnspan=3, padx=10, pady=10, sticky="w")
    elif escolha_cate == "fii":
        frame_fii.grid(row=linha_frames, column=0, columnspan=3, padx=10, pady=10, sticky="w")
    elif escolha_cate == "renda_fixa":
        frame_renda.grid(row=linha_frames, column=0, columnspan=3, padx=10, pady=10, sticky="w")


def montar():
    escolhidos = []

    for categoria, itens in var_check.items():
        for codigo, var in itens.items():
            if var.get() == 1:
                dados = opcoes_invest[categoria][codigo]
                escolhidos.append((codigo, dados))
    if len(escolhidos) == 0:
        messagebox.showwarning(
            "NADA SELECIONADO",
            "MARQUE PELO MENOS UMA ALTERNATIVA PARA MONTAR A SUA CARTEIRA",
        )
        return

    text_carteira = "Sua carteira selecionada:\n\n"
    for codigo, dados in escolhidos:
        text_carteira = text_carteira + (
            f"- {codigo} ({dados['nome']}) | Valor aproximado: {dados['valor']}\n"
            f"  Tipo: {dados['tipo']} | Pagamento: {dados['pagamento']}\n"
            f"  Variação: {dados['variacao']}\n\n"
        )
    label_resumo.config(text=text_carteira)
    messagebox.showinfo("Carteira montada", text_carteira)


janela = tk.Tk()
janela.title("Educação Financeira do Luizinho - Renda, Gastos e investimentos")
janela.geometry("870x650")

canvas = tk.Canvas(janela)
scrollbar = tk.Scrollbar(janela, orient="vertical", command=canvas.yview)
canvas.configure(yscrollcommand=scrollbar.set)

scrollbar.pack(side="right", fill="y")
canvas.pack(side="left", fill="both", expand=True)

conteudo = tk.Frame(canvas)
janela_canvas = canvas.create_window((0, 0), window=conteudo, anchor="nw")


def atualizar_rolagem(event):
    canvas.configure(scrollregion=canvas.bbox("all"))


def ajustar_largura(event):
    canvas.itemconfig(janela_canvas, width=event.width - 20)


def rolar_mouse(event):
    canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")


conteudo.bind("<Configure>", atualizar_rolagem)
canvas.bind("<Configure>", ajustar_largura)
canvas.bind_all("<MouseWheel>", rolar_mouse)

label_renda = tk.Label(conteudo, text="Renda mensal (R$):")
label_renda.grid(row=0, column=0, padx=10, pady=10, sticky="w")
entry_renda = tk.Entry(conteudo, width=20)
entry_renda.grid(row=0, column=1, padx=10, pady=10, sticky="w")

linha = 1
for nome in nomes_gastos:
    lbl_gastos = tk.Label(conteudo, text=nome + ":")
    lbl_gastos.grid(row=linha, column=0, padx=10, pady=10, sticky="w")

    entry_gastos = tk.Entry(conteudo, width=20)
    entry_gastos.grid(row=linha, column=1, padx=10, pady=4, sticky="w")

    entradas_gastos.append(entry_gastos)
    linha = linha + 1

botao_calcular = tk.Button(conteudo, text="Calcular", command=calcular)
botao_calcular.grid(row=linha, column=0, columnspan=2, pady=12)

linha = linha + 1

label_resultado = tk.Label(
    conteudo,
    text="Preencha os campos e clique em Calcular.",
    justify="left",
    wraplength=480,
)
label_resultado.grid(row=linha, column=0, columnspan=2, padx=10, pady=6, sticky="w")

linha = linha + 1

btn_acoes = tk.Button(
    conteudo,
    text="Ações (volatilidade/compra e venda)",
    command=lambda: mostrar_cada("acoes"),
)
btn_acoes.grid(row=linha, column=0, padx=10, pady=10, sticky="w")

btn_fii = tk.Button(
    conteudo,
    text="Fundos Imboliriários(dividendos)",
    command=lambda: mostrar_cada("fii"),
)
btn_fii.grid(row=linha, column=1, padx=8, pady=10, sticky="w")

btn_renda = tk.Button(
    conteudo,
    text="Renda fixa(Segurança)",
    command=lambda: mostrar_cada("renda_fixa"),
)
btn_renda.grid(row=linha, column=2, padx=10, pady=8, sticky="w")

linha = linha + 1
linha_frames = linha

frame_acoes = tk.LabelFrame(conteudo, text="Opções de AÇÕES", padx=10, pady=10)
frame_fii = tk.LabelFrame(conteudo, text="Opções de FII", padx=10, pady=10)
frame_renda = tk.LabelFrame(conteudo, text="Opções de RENDA FIXA", padx=10, pady=10)


def criar_checkbox(categoria, frame_principal):
    linha_chk = 0
    for codigo, dados in opcoes_invest[categoria].items():
        var = tk.IntVar()
        var_check[categoria][codigo] = var

        text_checkbox = (
            f"{codigo} - {dados['nome']} ({dados['valor']}) | "
            f"Pgto: {dados['pagamento']} | {dados['variacao']}"
        )

        check = tk.Checkbutton(
            frame_principal,
            text=text_checkbox,
            variable=var,
            anchor="w",
            justify="left",
        )
        check.grid(row=linha_chk, column=0, sticky="w", pady=0, padx=0)
        linha_chk += 1


criar_checkbox("acoes", frame_acoes)
criar_checkbox("fii", frame_fii)
criar_checkbox("renda_fixa", frame_renda)
frame_acoes.grid(row=linha_frames, column=0, columnspan=3, padx=10, pady=10, sticky="w")

linha = linha + 1

btn_montar = tk.Button(
    conteudo,
    text="Montar minha carteira",
    command=montar,
    pady=10,
)
btn_montar.grid(row=linha, column=0, columnspan=3, padx=10, pady=10, sticky="w")

linha = linha + 1

label_resumo = tk.Label(
    conteudo,
    text="Marque os ativos de seu interesse e clique em 'montar carteira'",
    justify="left",
)
label_resumo.grid(row=linha, column=0, columnspan=3, padx=10, pady=6, sticky="w")

janela.mainloop()