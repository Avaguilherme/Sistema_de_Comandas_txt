from ex082.lib.interface import *
from ex082.lib.arquivo import *
from time import sleep


if not existe_arquivo('cardapio.txt'):
    cria_arquivo('cardapio.txt')

if not existe_arquivo('comandas.txt'):
    cria_arquivo('comandas.txt')

if not existe_arquivo('historico.txt'):
    cria_arquivo('historico.txt')

while True:
    opcao = menu('Visualizar as comandas cadastradas', 'Cadastrar/Atualizar a comanda', 'Visualizar o cardápio', 'Exportar a conta da comanda', 'Acessar histórico', 'Sair do sistema')
    if opcao == 1:
        cabecalho('COMANDAS CADASTRADAS')
        ler_arquivo('comandas.txt')
    elif opcao == 2:
        cabecalho('CADASTRO/ATUALIZAÇÃO DE COMANDA')
        while True:
            cabecalho('[1] - Cadastrar uma nova comanda\n[2] - Atualizar uma comanda já existente\n[3] - Para voltar ao menu')
            alternativa = validacao("Digite o que você deseja: ", int, 'pos')
            if alternativa > 3:
                print('\n\033[1;31mDigite apenas uma das alternativas mostradas anteriormente!\033[m\n')
                continue
            elif alternativa == 1:
                comanda = cria_comanda()
                if comanda:
                    cadastra_comanda('comandas.txt', comanda)
                break
            elif alternativa == 2:
                if checa_comanda():
                    cabecalho('ATUALIZAR COMANDAS CADASTRADAS')
                    ler_arquivo('comandas.txt')
                    atualiza_comanda()
                    break
                else:
                    print('\n\033[1;31mNão foi cadastrado nenhuma comanda até então!\033[m\n')
                    break
            else:
                break
    elif opcao == 3:
        cabecalho('CARDÁPIO')
        ler_arquivo('cardapio.txt')
    elif opcao == 4:
        if checa_comanda():
            cabecalho('EXPORTAR A COMANDA')
            exporta_comanda()
        else:
            print('\n\033[1;31mNão foi cadastrado nenhuma comanda até então!\033[m\n')
    elif opcao == 5:
        if checa_historico():
            cabecalho('EXPORTAR HISTÓRICO')
            ler_arquivo('historico.txt')
        else:
            print('\n\033[1;31mNão foi cadastrado nenhuma comanda até então!\033[m\n')
    else:
        cabecalho('\033[1;32mFechando o sistema...\033[m')
        break
    sleep(2)