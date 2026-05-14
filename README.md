# > Simulador de Recarga para Carros Elétricos (GoodWe)

![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)
![OOP](https://img.shields.io/badge/Paradigma-POO-green?style=for-the-badge)

Este projeto é um **Simulador de Recarga Inteligente** desenvolvido como parte de um desafio acadêmico em parceria com a empresa **GoodWe**. O objetivo foi criar uma ferramenta robusta via terminal para auxiliar usuários de veículos elétricos a monitorar o custo e o tempo de carregamento de forma dinâmica.

## > Funcionalidades Técnicas

O sistema utiliza conceitos avançados de **Programação Orientada a Objetos (POO)** e bibliotecas modernas para entregar uma interface rica no terminal:

* **Tabela Interativa:** Exibição de dados estruturados utilizando a biblioteca `rich`.
* **Lógica de Tarifação Inteligente:** Utiliza o módulo `time` para verificar o horário local. Se a recarga ocorrer no horário de pico (das **18h às 21h**), o sistema aplica automaticamente uma taxa adicional de **20%** no valor final.
* **Simulação em Tempo Real:** Interface interativa que mostra o progresso da recarga subindo no terminal de acordo com a quantidade de energia (kWh) escolhida pelo usuário.
* **Validação de Bateria:** Verificação automática para garantir que a carga solicitada não ultrapasse a capacidade máxima (100%) da bateria do veículo.

## > Tecnologias Utilizadas

* **Python 3.14**
* **POO (Classes e Métodos)**
* **Módulos:** `time`, `datetime`, `rich`.

## > Estrutura do Código

* `Tesla`: Classe principal que gerencia o estado da bateria, cálculos de pagamento e o processo de carga.
* `carregar()`: Método responsável pela lógica de abastecimento e validação de limites.
* `simulador.py`: Script principal que executa a interface e as chamadas de sistema.

## > Como Executar

1.  Clone o repositório:
    ```bash
    git clone [https://github.com/felipecanazza3-dev/Simulador-de-recarga-em-carro-eletrico.git](https://github.com/felipecanazza3-dev/Simulador-de-recarga-em-carro-eletrico.git)
    ```
2.  Instale as dependências (necessário para a tabela interativa):
    ```bash
    pip install rich
    ```
3.  Rode o simulador:
    ```bash
    python simulador.py
    ```

---
**Projeto Acadêmico para a GoodWe** | Desenvolvido por **Felipe Canazza** >
