# Sistema de Comandas em Python

Sistema de gerenciamento de comandas desenvolvido em Python, com interface de linha de comando (CLI) e persistência de dados em arquivos de texto (`.txt`).

Este projeto foi desenvolvido como exercício de encerramento do **Mundo 03 do Curso de Python do Curso em Vídeo**, ministrado por Gustavo Guanabara. Seu objetivo foi aplicar os conhecimentos adquiridos durante o curso em uma aplicação prática, explorando principalmente modularização, organização de código, validação de entradas e manipulação de arquivos.

## Funcionalidades

- **Cadastro de comandas:** criação de comandas individuais, identificadas pelo número da mesa e nome do responsável.
- **Atualização de comandas:** inclusão de novos produtos em comandas existentes.
- **Consulta de comandas:** visualização das comandas cadastradas no sistema.
- **Consulta do cardápio:** apresentação dos produtos e respectivos preços.
- **Exportação de contas:** leitura dos pedidos, cálculo do valor total e apresentação da conta.
- **Encerramento de comandas:** remoção do registro da comanda e exclusão de seu arquivo individual após a confirmação do pagamento.

## Tecnologias e conceitos aplicados

- Python 3
- Manipulação de arquivos (`open`, `read`, `write`, `seek` e `os.remove`)
- Modularização e organização em pacotes
- Funções e reutilização de código
- Estruturas condicionais e de repetição
- Listas e manipulação de strings
- Validação de entradas
- Tratamento de exceções
- Persistência de dados em arquivos de texto

## Estrutura do projeto

```text
ex082/
├── sistema.py
├── cardapio.txt
├── comandas.txt
└── lib/
    ├── interface/
    │   ├── __init__.py
    │   └── minhas_funcoes.py
    └── arquivo/
        └── __init__.py
```

## Como executar

**1.** Certifique-se de ter o Python 3 instalado.

**2.** Clone este repositório:

```bash
git clone https://github.com/Avaguilherme/sistema-de-comandas-python.git
```

**3.** Acesse a pasta do projeto:

```bash
cd sistema-de-comandas-python
```

**4.** Execute o arquivo principal:

```bash
python sistema.py
```

## Persistência de dados

O sistema utiliza arquivos de texto (`.txt`) para armazenar as informações:

- `cardapio.txt`: contém os produtos disponíveis e seus respectivos preços.
- `comandas.txt`: mantém o registro das comandas cadastradas.
- Arquivos individuais: armazenam os pedidos de cada comanda.

Não há utilização de banco de dados neste projeto.

## Limitações e possibilidades de evolução

Por utilizar arquivos de texto como mecanismo de persistência, o projeto apresenta limitações em relação à integridade, consulta e gerenciamento simultâneo de dados.

Entre as possibilidades de evolução estão:

- Implementação de banco de dados com SQL.
- Melhorias no gerenciamento e na organização dos registros.
- Implementação de relatórios de vendas e histórico de contas.
- Desenvolvimento de uma interface gráfica ou aplicação web.

## Contexto educacional

Projeto desenvolvido individualmente como exercício prático de conclusão do **Mundo 03 do Curso de Python — Curso em Vídeo**, com o propósito de consolidar os fundamentos da linguagem e aplicá-los na construção de uma pequena aplicação funcional.
