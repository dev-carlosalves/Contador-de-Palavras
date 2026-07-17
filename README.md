# Contador Inteligente

## Descrição
O **Contador Inteligente** é um aplicativo de terminal desenvolvido em Python projetado especialmente para consolidação de conhecimentos iniciais em programação. Ele permite que o usuário realize contagens numéricas crescentes, regressivas ou totalmente personalizadas com definição de início, fim e passo da contagem. 

Este projeto faz parte de uma trilha de aprendizado progressivo de 14 projetos, sendo o **Projeto 6 do Nível 2**, com foco na divisão estruturada do código por meio de funções, laços de repetição e manipulação de listas e estruturas condicionais simples.

## Funcionalidades
- **Contagem crescente**: Uma contagem automática rápida de 1 a 10.
- **Contagem regressiva**: Uma contagem automática rápida de 10 a 1.
- **Contagem personalizada**: O usuário escolhe o início, o fim e o passo. O sistema calcula automaticamente o sentido da contagem (crescente ou decrescente) e ajusta possíveis erros no passo fornecido (como passos nulos ou negativos).

## Tecnologias
- Python 3

## Como executar

1. **Instalar o Python**: Certifique-se de ter o Python 3 instalado no seu computador.
2. **Abrir o terminal**: Abra o prompt de comando (CMD), PowerShell ou terminal de sua preferência.
3. **Navegar até a pasta**: Use o comando `cd` para ir até a pasta do projeto:
   ```bash
   cd Contador-Inteligente
   ```
4. **Executar**: Inicie o aplicativo com o comando:
   ```bash
   python main.py
   ```

## Estrutura do projeto
A organização de arquivos do repositório é a seguinte:
```text
Contador-Inteligente/
│
├── main.py          # Arquivo contendo todo o código da aplicação
├── README.md        # Documentação do projeto (este arquivo)
├── .gitignore       # Definição de arquivos e pastas a serem ignorados pelo Git
└── LICENSE          # Licença de uso livre (MIT)
```

## Conceitos praticados
Como parte do **Nível 2** da trilha de aprendizado, os seguintes conceitos fundamentais do Python foram praticados neste projeto:
- **Funções (`def`)**: Modularização do código para separar responsabilidades e evitar repetição de lógica.
- **Estruturas de repetição (`while`)**: Utilização de laços para realizar a contagem numérica de forma dinâmica e interativa.
- **Condicionais (`if`, `elif`, `else`)**: Controle de fluxo para decisões de menu, direção de contagem e validação de passo.
- **Operadores aritméticos e lógicos**: Cálculos incrementais e comparações lógicas.
- **Entrada e saída de dados**: Interações com o usuário via terminal usando `input()` e `print()`.
- **Tratamento de exceções básico**: Captura de erros de tipo de dados (`ValueError`) ao solicitar entradas numéricas inteiras.
- **Organização do código**: Estruturação limpa seguindo boas práticas de legibilidade e documentação (docstrings).
