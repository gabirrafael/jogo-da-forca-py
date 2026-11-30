import random
import os

palavras = [
    'abacaxi',
    'morango',
    'abacate',
    'caju',
    'pitanga',
    'alface',
    'cenoura',
    'tomate',
    'rabanete',
    'legumes',
    'cachorro',
    'gato',
    'tigre',
    'coiote',
    'computador',
    'janela',
    'montanha',
    'elefante',
    'homem',
    'mulher',
]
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

    palavra_secreta = random.choice(palavras)
    letras_descobertas = ['_'] * len(palavra_secreta)
    vidas = 6
    letras_usadas = []

    print('\nBem-vindo ao J̳o̳g̳o̳ ̳d̳a̳ ̳F̳o̳r̳c̳a̳!\n')

    print('Você terá 𝟲 vidas para adivinhar a palavra secreta.')
    print('Vamos lá?\n')

    while vidas > 0 and '_' in letras_descobertas:
        print(estagios[vidas])
        print(' '.join(letras_descobertas))
        print(f'\nVidas restantes: {vidas} ❤️')
        chute = input('\nPor favor, chute uma letra: \n').lower()
        
        if chute in letras_usadas:
            print(f'A letra {chute} já foi utilizada. Tente novamente com outra letra.')
            continue
        
        if len(chute) != 1 or not chute.isalpha():
            print('Entrada inválida. Digite apenas uma letra.')
            continue

        letras_usadas.append(chute)
        print(f'Letras chutadas: {", ".join(letras_usadas)}')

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