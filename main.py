# -*- coding: utf-8 -*-

def mostrar_menu():
    """
    Exibe as opções do menu principal no terminal.
    """
    print("==================================================")
    print("CONTADOR INTELIGENTE")
    print("==================================================")
    print("1 - Contagem crescente")
    print("2 - Contagem regressiva")
    print("3 - Contagem personalizada")
    print("0 - Sair")


def obter_inteiro(mensagem):
    """
    Solicita uma entrada do usuário e valida se é um número inteiro válido.
    Em caso de valor inválido (como letras ou vazio), exibe mensagem de erro
    e solicita a entrada novamente.
    """
    while True:
        try:
            return int(input(mensagem))
        except ValueError:
            print("Valor inválido.")


def realizar_contagem(inicio, fim, passo):
    """
    Realiza a contagem a partir de um valor inicial até um valor final
    com o passo determinado. Valida o passo de acordo com as regras:
    - Se for 0, altera para 1 e avisa o usuário.
    - Se for negativo, transforma em positivo.
    """
    # Validações e ajustes do passo da contagem
    if passo == 0:
        print("Passo inválido.")
        print("Será utilizado o passo 1.")
        passo = 1
    elif passo < 0:
        passo = abs(passo)

    print("\nIniciando contagem...")

    # Contagem Crescente (Início menor ou igual ao Fim)
    if inicio <= fim:
        atual = inicio
        while atual <= fim:
            print(atual)
            atual += passo

    # Contagem Regressiva (Início maior que o Fim)
    else:
        atual = inicio
        while atual >= fim:
            print(atual)
            atual -= passo

    print("Contagem concluída.\n")


def contagem_crescente():
    """
    Executa a contagem pré-definida de 1 até 10, de 1 em 1.
    """
    realizar_contagem(1, 10, 1)


def contagem_regressiva():
    """
    Executa a contagem pré-definida de 10 até 1, de 1 em 1.
    """
    realizar_contagem(10, 1, 1)


def contagem_personalizada():
    """
    Gerencia a contagem personalizada solicitando os parâmetros
    de início, fim e passo ao usuário.
    """
    inicio = obter_inteiro("Digite o número inicial: ")
    fim = obter_inteiro("Digite o número final: ")
    passo = obter_inteiro("Digite o passo da contagem: ")
    realizar_contagem(inicio, fim, passo)


def main():
    """
    Função principal que gerencia o fluxo de controle do programa.
    """
    while True:
        mostrar_menu()
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            contagem_crescente()
        elif opcao == "2":
            contagem_regressiva()
        elif opcao == "3":
            contagem_personalizada()
        elif opcao == "0":
            print("\nObrigado por utilizar o Contador Inteligente.")
            print("Até logo!")
            break
        else:
            print("\nOpção inválida.\n")


if __name__ == "__main__":
    main()
