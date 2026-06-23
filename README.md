# Jogo da Velha

Este repositório contém uma programaçao simples do jogo da velha em Python.

## Participantes
- Gabriel Gouvea Fernandes
- Gabrielli Rocha Balbino
- Miguel Santos Gomes da Silva
- Eloá Muniz

## Como funciona

O arquivo principal é `jogoDaVelha.py` e ele executa uma partida de jogo da velha no terminal.

1. O jogo cria um tabuleiro 3x3 com espaços vazios representados por `-`.
2. Os jogadores alternam turnos entre `X` e `O`.
3. Em cada turno, o jogador informa a posição desejada no formato `linha coluna`, por exemplo `0 2`.
4. O código valida se a entrada está no formato correto e se a posição ainda está livre.
5. Depois de cada jogada, o programa verifica se o jogador atual venceu.
6. O jogo termina quando um jogador vence ou quando todas as 9 posições são preenchidas, resultando em empate.

## Funções principais

- `criarTabuleiro()`: cria e retorna o tabuleiro inicial como uma matriz 3x3.
- `exibirTabuleiro(tabuleiro)`: mostra o tabuleiro no terminal.
- `entradaValida(entrada)`: valida se a entrada do jogador está no formato `0 0`, `1 2`, etc.
- `verificarVencedor(tabuleiro, jogador)`: verifica se o jogador atual ganhou em alguma linha, coluna ou diagonal.
- `jogar_partida()`: controla o fluxo do jogo, alterna os jogadores, lê entradas e detecta fim de jogo.

## Como executar

Execute o arquivo **jogoDaVelha.py** usando Python:


`python jogoDaVelha.py`


## Regras de entrada

- Digite a posição no formato `linha coluna`.
- `linha` e `coluna` devem ser valores entre `0` e `2`.
- A posição deve estar vazia para que a jogada seja aceita.

## Resultado

- Se um jogador formar uma linha, coluna ou diagonal com três símbolos iguais, ele vence.
- Se todas as posições forem preenchidas sem vencedor, o jogo termina em empate (`Deu velha!`).
