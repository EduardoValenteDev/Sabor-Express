import os
from flask import Flask, jsonify, request, send_from_directory
from flask_cors import CORS

app = Flask(__name__)
CORS(app)
@app.route('/')
def index():
    return send_from_directory('.', 'index.html')

restaurantes = [{'nome': 'Saborizados', 'categoria': 'Fitness', 'ativo': True},
                {'nome': 'Divino Sabor', 'categoria': 'Prato Feito', 'ativo': True},   # Dicionário
                {'nome': 'PizzaPlaza', 'categoria': 'Italiano', 'ativo': False}]
'''Dicionário do restaurante, onde cada restaurante é representado por um dicionário com as chaves 'nome', 'categoria' e 'ativo'. A chave 'ativo' indica se o restaurante está ativo ou não.'''

def exibir_nome_do_programa():
    ''' Função responsável por exibir o nome do programa '''
    print('𝕊𝕒𝕓𝕠𝕣 𝔼𝕩𝕡𝕣𝕖𝕤𝕤\n')  # Utilizei Fsymbols para esta caligrafia 

def exibir_menu():
    ''' Função responsável por exibir o menu de opções para o usuário '''
    print('1. Cadastrar restaurante')
    print('2. Listar restaurantes')
    print('3. Ativar restaurante/Desativar restaurante')
    print('4. Sair\n')

def exibir_subtitulo(texto):
    ''' Função responsável por exibir um subtítulo '''
    os.system('cls')
    linha = '*' * (len(texto))
    print(linha)
    print(texto)
    print(linha)
    print()

def finalizar_app():
    ''' Função responsável por finalizar o programa '''
    exibir_subtitulo('Obrigado por usar o Sabor Express! Até a próxima!')

def voltar_ao_menu_principal():
    ''' Função resposável por levar o usuário ao menu principal '''
    input('\nDigite uma tecla para voltar ao menu: ')
    main()

def opcao_invalida():
    ''' Função verificadora de opção inválida '''
    print('Opção inválida. Por favor, escolha uma opção válida.\n')
    voltar_ao_menu_principal()

def cadastrar_restaurante():
    ''' Essa função serve para cadastrar um novo restaurante 
    
    Inputs: 
    - Nome restaurante
    - Categoria do restaurante

    Outputs:
    - Adiciona um novo restaurante à lista de restaurantes, com o status de 'ativo' definido como False por padrão.
    
    '''
    exibir_subtitulo('Cadastrar novos restaurantes')
    nome_do_restaurante = input('Digite o nome do restaurante que deseja cadastrar: ')
    categoria = input(f'Digite a categoria do restaurante {nome_do_restaurante}: ')
    dados_de_restaurante = {'nome': nome_do_restaurante, 'categoria': categoria, 'ativo': False}
    restaurantes.append(dados_de_restaurante)
    print(f'\nRestaurante "{nome_do_restaurante}" cadastrado com sucesso!')
    voltar_ao_menu_principal()

def listar_restaurantes():
    ''' Essa função serve para listar os restaurantes cadastrados '''
    exibir_subtitulo('Lista de restaurantes cadastrados')

    print(f'{'Nome do restaurante'.ljust(22)} | {'Categoria'.ljust(22)} | Status')
    for restaurante in restaurantes:
        nome_restaurante = restaurante['nome']
        categoria = restaurante['categoria']
        ativo = 'Ativado' if restaurante['ativo'] else 'Desativado'
        print(f'- {nome_restaurante.ljust(20)} | {categoria.ljust(20)} | {ativo}')

    voltar_ao_menu_principal()

def alternar_estado_do_restaurante():
    ''' Essa função serve para ativar ou desativar um restaurante '''
    exibir_subtitulo('Alternando estado do restaurante')
    nome_restaurante = input('Digite o nome do restaurante que deseja ativar/desativar: ')
    restaurante_encontrado = False
    for restaurante in restaurantes:
        if nome_restaurante == restaurante['nome']:
            restaurante_encontrado = True
            restaurante['ativo'] = not restaurante['ativo']
            mensagem = f'O estado do restaurante {nome_restaurante} foi alterado com sucesso' if restaurante['ativo'] else f'O restaurante {nome_restaurante} foi desativado com sucesso'
            print(mensagem)

    if not restaurante_encontrado:
        print('Restaurante não encontrado. Por favor, verifique o nome e tente novamente.')

    voltar_ao_menu_principal()


def escolher_opcao():
    ''' Essa função serve para escolher a opção desejada pelo usuário '''
    try:
        opcao_escolhida = int(input('Escolha uma opção: '))

        if opcao_escolhida == 1:
            cadastrar_restaurante()

        elif opcao_escolhida == 2:
            listar_restaurantes()

        elif opcao_escolhida == 3:
            alternar_estado_do_restaurante()
            voltar_ao_menu_principal()

        elif opcao_escolhida == 4:
            finalizar_app()

        else:
            opcao_invalida()

    except ValueError:
        opcao_invalida()

def main():
    ''' Função principal do programa, responsável por iniciar a aplicação '''
    os.system('cls')
    exibir_nome_do_programa()
    exibir_menu()
    escolher_opcao()


@app.route('/restaurantes', methods=['GET'])
def api_listar():
    return jsonify(restaurantes)

@app.route('/restaurantes', methods=['POST'])
def api_cadastrar():
    dados = request.json
    novo = {'nome': dados['nome'], 'categoria': dados['categoria'], 'ativo': False}
    restaurantes.append(novo)
    return jsonify({'mensagem': f'Restaurante {novo["nome"]} cadastrado!'}), 201

@app.route('/restaurantes/<nome>/alternar', methods=['PUT'])
def api_alternar(nome):
    for r in restaurantes:
        if r['nome'] == nome:
            r['ativo'] = not r['ativo']
            return jsonify({'mensagem': 'Estado alterado', 'ativo': r['ativo']})
    return jsonify({'erro': 'Restaurante não encontrado'}), 404



if __name__ == '__main__':
    app.run(debug=True)

