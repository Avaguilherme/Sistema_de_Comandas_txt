from .minhas_funcoes import validacao


def cabecalho(txt,tam=20):
    print('--'*tam)
    print(txt.center(tam*2))
    print('--'*tam)

def menu(*opcoes):
    lista = []
    for opcao in opcoes:
        lista.append(opcao)
    cabecalho('MENU INICIAL')
    for i, opcao in enumerate(lista):
        print(f'\033[1;34m[{i+1}] -\033[m \033[1;35m{opcao}\033[m')
    print('--'*20)
    while True:
        opcao = validacao('Digite a opção que você deseja: ',int,'pos')
        if opcao >= len(lista) +1:
            print('\033[1;31mEssa opção não existe! Digite novamente.\033[m')
            continue
        break
    return opcao

