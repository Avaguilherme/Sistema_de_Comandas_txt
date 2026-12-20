from ex082.lib.interface import *
from datetime import datetime
import os

def existe_arquivo(nome):
    try:
        a = open(nome, 'rt', encoding='utf-8')
        a.close()
    except (FileNotFoundError, FileExistsError):
        return False
    else:
        return True

def cria_arquivo(nome):
    try:
        a = open(nome, 'wt+', encoding='utf-8')
        a.close()
    except Exception as erro:
        print(f'Ocorreu um erro de {erro} ao criar o arquivo!')

def ler_arquivo(nome):
    try:
        a = open(nome, 'rt', encoding='utf-8')
    except Exception as erro:
        print(f'Ocorreu um erro de {erro} ao vizualizar o arquivo!')
    else:
        print(f'\033[1;33m{a.read()}\033[m')
        a.close()

def cadastra_comanda(arquivo, comanda):
    try:
        a = open(arquivo, 'at', encoding='utf-8')
    except Exception as erro:
        print(f'Não foi possível realizar o cadastro devido ao erro {erro}')
    else:
        a.write(f'{comanda}\n')
        a.close()


def cria_comanda():
    while True:
        mesa = validacao("Digite o número da mesa: " ,int, 'pos')
        nome = validacao('Digite o nome do responsável pela comanda: ', str).upper().strip()
        print('--'*20)
        arquivo = 'MESA ' + str(mesa) + " : " + nome
        nova_comanda = 'MESA ' + str(mesa) + " - " + nome + '.txt'                                 
        if not existe_arquivo(nova_comanda):
            cria_arquivo(nova_comanda)
            print('\n\033[1;32mComanda cadastrada com sucesso!\033[m\n')
            return arquivo
        else:
            print('Comanda já existente!')
            continue

def gera_pedidos():
    cabecalho('CARDÁPIO')
    cardapio = open('cardapio.txt','rt',encoding='utf-8')
    c = 0
    for linha in cardapio:
        print(f'\033[1m[{c+1}] -\033[m \033[1;33m{linha}\033[m')
        c += 1
    print('--'*20)
    cardapio.seek(0)
    while True:
        numero = validacao('Digite o número do pedido: ', int, 'pos')
        if numero > c:
            print('Esse pedido não está no cardápio! Tente novamente.')
            continue
        else:
            p = 1
            for linha in cardapio:
                if numero == p:
                    pedido = str(linha).strip()
                    break
                p += 1
        cardapio.close()
        break
    return pedido

def atualiza_comanda():
    while True:
        mesa = validacao("Digite o número da mesa: " ,int, 'pos')
        nome = validacao('Digite o nome do responsável pela comanda: ', str).upper().strip()
        comanda = 'MESA ' + str(mesa) + " - " + nome + '.txt'
        if existe_arquivo(comanda):
            pedido = gera_pedidos()
            a = open(comanda, 'at',encoding='utf-8')
            a.write(f'{pedido}\n')
            a.close()
            print('\n\033[1;32mPedido adicionado com sucesso!\033[m')
            break
        else:
            print('\n\033[1;31mComanda não encontrada ou digitada incorretamente!\033[m\n')
            continue

def importa_historico(comanda, total):
    try:
        a = open('historico.txt', 'at', encoding='utf-8')
        hoje = datetime.now()
        data = hoje.strftime("%d/%m/%y - %H:%M:%S")
        a.write(f'{comanda} - TOTAL: R${total} - {data}\n')
        a.close()
    except Exception as erro:
        print(f'Não foi possível importa a comanda ao histórico devido ao erro {erro}')

def retira_comanda(mesa,nome):
    comanda = 'MESA ' + str(mesa) + " : " + nome
    a = open('comandas.txt', 'rt', encoding='utf-8')
    material = ''
    for linha in a:
        if linha.strip() != comanda:
            material += linha
        else:
            continue
    a.close()
    a = open('comandas.txt', 'wt', encoding='utf-8')
    a.write(material)
    a.close()
            
def exporta_comanda():
    while True:
        ler_arquivo('comandas.txt')
        mesa = validacao("Digite o número da mesa: " ,int, 'pos')
        nome = validacao('Digite o nome do responsável pela comanda: ', str).upper().strip()
        print('--'*20)
        comanda = 'MESA ' + str(mesa) + " - " + nome + '.txt'
        identificacao = 'MESA ' + str(mesa) + " - " + nome
        if existe_arquivo(comanda):
            ler_arquivo(comanda)
            a = open(comanda,'rt',encoding='utf-8')
            pedido = []
            total = 0
            for linha in a:
                linha.strip()
                pedido = linha.split(' - ')
                total += float(pedido[1])
            print(f'Valor total da comanda: R${round(total,2)}\n')
            a.close()
            while True:
                print(f'[1] - Apagar comanda do sistema (já paga)\n[2] - Manter comanda no sistema\n')
                alternativa = validacao('Digite o que você deseja: ',int,'pos')
                if alternativa == 1:
                    importa_historico(identificacao, total)
                    retira_comanda(mesa,nome)
                    os.remove(comanda)
                    print('\n\033[1;32mComanda retirada do sistema com sucesso!\033[m')
                    break
                elif alternativa == 2:
                    break
                else:
                    continue
            break
        else:
            print('\n\033[1;31mComanda não encontrada ou digitada incorretamente!\033[m\n')
            continue


def checa_comanda():
    a = open('comandas.txt', 'rt', encoding='utf-8')
    c = 0
    for linha in a:
        if 'MESA' in linha:
            c += 1
    a.close()
    if c > 0:
        return True
    else:
        return False

def checa_historico():
    a = open('historico.txt', 'rt', encoding='utf-8')
    c = 0
    for linha in a:
        if 'MESA' in linha:
            c += 1
    a.close()
    if c > 0:
        return True
    else:
        return False
