def criarTabuleiro():
    """Cria e retorna uma matriz 3x3 com espaços vazios."""
    return [
        ["-", "-", "-"],
        ["-", "-", "-"],
        ["-", "-", "-"]
    ]

def exibirTabuleiro(tabuleiro):
    """Mostra a matriz do tabuleiro pronta para jogar."""
    print("\n")
    for i, linha in enumerate(tabuleiro):
        # Acessa cada elemento da linha
        print(linha[0],  linha[1],  linha[2] )
    print("\n")

def entradaValida(entrada):
    """Valida se a string digitada está no formato correto (ex: '0 1')."""
    return (
        len(entrada) == 3
        and entrada[0] in "012"
        and entrada[2] in "012"
    )

def verificarVencedor(tabuleiro, jogador):
    """Verifica se o jogador atual venceu em linhas, colunas ou diagonais."""
    # Verificar linhas
    if tabuleiro[0][0] == tabuleiro[0][1] == tabuleiro[0][2] == jogador: return True
    if tabuleiro[1][0] == tabuleiro[1][1] == tabuleiro[1][2] == jogador: return True
    if tabuleiro[2][0] == tabuleiro[2][1] == tabuleiro[2][2] == jogador: return True

    # Colunas
    if tabuleiro[0][0] == tabuleiro[1][0] == tabuleiro[2][0] == jogador: return True
    if tabuleiro[0][1] == tabuleiro[1][1] == tabuleiro[2][1] == jogador: return True
    if tabuleiro[0][2] == tabuleiro[1][2] == tabuleiro[2][2] == jogador: return True

    # Diagonais
    if tabuleiro[0][0] == tabuleiro[1][1] == tabuleiro[2][2] == jogador: return True
    if tabuleiro[0][2] == tabuleiro[1][1] == tabuleiro[2][0] == jogador: return True

    return False

def jogar_partida():
    """Função principal que gerencia o fluxo e os turnos do jogo."""
    tabuleiro = criarTabuleiro()
    jogadorAtual = "X"
    totalJogadas = 0

    print("=== JOGO DA VELHA ===")

    while totalJogadas < 9:
        exibirTabuleiro(tabuleiro)
        entrada = input(f"Jogador {jogadorAtual}, digite a posição (Linha e Coluna, ex: 0 2): ")

        if entradaValida(entrada):
            # Acessa a linha e coluna usando a matriz
            linha = int(entrada[0])
            coluna = int(entrada[2])
        else:
            print("Entrada inválida! Use o formato 'Linha[0-2] Espaço Coluna[0-2]'.")
            continue

        # Graças à matriz, o acesso é facil: tabuleiro[linha][coluna]
        if tabuleiro[linha][coluna] != "-":
            print("Posição já ocupada! Tente novamente.")
            continue

        # Realiza a jogada
        tabuleiro[linha][coluna] = jogadorAtual
        totalJogadas += 1

        # Verifica se houve vitória
        if verificarVencedor(tabuleiro, jogadorAtual):
            exibirTabuleiro(tabuleiro)
            print(f"Parabéns! O jogador {jogadorAtual} venceu!")
            return

        # Alterna o jogador
        if jogadorAtual == "X":
            jogadorAtual = "O"
        else:
            jogadorAtual = "X"

    # Se sair do loop sem retornar vitória, atingiu 9 jogadas
    exibirTabuleiro(tabuleiro)
    print("Deu velha! O jogo terminou em empate.")

jogar_partida()