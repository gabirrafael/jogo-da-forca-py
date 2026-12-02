#deixar dica do que é, e quantidade de letras
import random
import os

categorias = {
    'Frutas': ['abacaxi', 'morango', 'abacate', 'caju', 'pitanga', 'tomate'],
    'Legumes': ['alface', 'cenoura', 'rabanete', 'pepino', 'mandioca', 'batata'],
    'Animais': ['cachorro', 'gato', 'coiote', 'tigre', 'rinoceronte', 'andorinha'],
    'Objetos': ['computador', 'janela', 'porta', 'quadro', 'faca', 'garfo'],
    'Lugares': ['praia', 'montanha', 'campo', 'cidade', 'parque', 'cinema']
}

estagios = [
    r'''
      +---+
      |   |
      O   |
     /|\  |
     / \  |
          |
    =========
    ''',
    r'''
      +---+
      |   |
      O   |
     /|\  |
     /    |
          |
    =========
    ''',
    r'''
      +---+
      |   |
      O   |
     /|\  |
          |
          |
    =========
    ''',
    r'''
      +---+
      |   |
      O   |
     /|   |
          |
          |
    =========
    ''',
    r'''
      +---+
      |   |
      O   |
      |   |
          |
          |
    =========
    ''',
    r'''
      +---+
      |   |
      O   |
          |
          |
          |
    =========
    ''',
    r'''
      +---+
      |   |
          |
          |
          |
          |
    =========
    '''
]

while True:

    categoria_escolhida = random.choice(list(categorias.keys()))
    palavra_secreta = random.choice(categorias[categoria_escolhida])
    letras_descobertas = ['_'] * len(palavra_secreta)
    vidas = 6
    letras_usadas = []

    print('\nBem-vindo ao J̳o̳g̳o̳ ̳d̳a̳ ̳F̳o̳r̳c̳a̳!\n')
    print('Você terá 𝟲 vidas para adivinhar a palavra secreta.\n')
    print('1 - Jogar *com* dica de categoria')
    print('2 - Jogar *sem* dica de categoria')

    modo_de_jogo = input('\nEscolha em qual modo deseja jogar: ').strip()

    while modo_de_jogo not in ['1', '2']:
        print('\nEscolha inválida, tente novamente.')
        modo_de_jogo = input('Escolha em qual modo deseja jogar: ').strip()
    if modo_de_jogo == '1':
        print(f'\nA categoria da sua palavra é: *{categoria_escolhida}*.')
    else:
        print('\nVocê escolheu jogar sem dica de categoria. Boa sorte!')

    while vidas > 0 and '_' in letras_descobertas:
        print(estagios[vidas])
        print(' '.join(letras_descobertas))
        print(f'\nVidas restantes: {vidas} ❤️')
        chute = input('\nPor favor, chute uma letra: ').lower()
        
        if chute in letras_usadas:
            print(f'A letra {chute} já foi utilizada. Tente novamente com outra letra.')
            continue
        
        if len(chute) != 1 or not chute.isalpha():
            print('Entrada inválida. Digite apenas uma letra.')
            continue

        letras_usadas.append(chute)
        print(f'\nLetras chutadas: {", ".join(letras_usadas)}')

        if chute in palavra_secreta:
            for posicao, letra in enumerate(palavra_secreta):
                if letra == chute:
                    letras_descobertas[posicao] = chute
        else:
            vidas = vidas - 1
            print(f'A letra *{chute}* não está na palavra.')

    if vidas == 0:
        print(f'\nVocê perdeu. A palavra secreta era: *{palavra_secreta}*.')
        print(estagios[vidas])
    else:
        print(f'\nVocê ganhou! A palavra secreta era: *{palavra_secreta}*.')

    jogar_novamente = input('\nDigite "S" para jogar novamente ou qualquer outra tecla para encerrar o jogo: ').upper()
    if jogar_novamente == 'S':
        os.system('cls')
    else:
        break