# 🪢 Jogo da Forca | Hangman Game

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)

*Ler em outro idioma: [English version below](#en-english-version)*

---

## 🇧🇷 Versão em Português

### 📖 Sobre o Projeto
Este é o clássico Jogo da Forca desenvolvido para linha de comando em Python[cite: 3]. O jogador tem 6 vidas para descobrir uma palavra secreta sorteada aleatoriamente, acompanhando o progresso visual em arte ASCII a cada erro e recebendo feedback em tempo real sobre as letras já utilizadas[cite: 3].

### ✨ Funcionalidades
* **Sorteio de palavras:** Seleção aleatória a partir de um banco de palavras variadas (frutas, legumes, animais e objetos) utilizando `random.choice`.
* **Arte ASCII dinâmica:** Exibição visual dos 7 estágios do boneco na forca conforme o número de vidas restantes diminui de 6 até 0.
* **Rastreamento de letras:** Armazenamento e exibição contínua das letras já chutadas na rodada, bloqueando tentativas repetidas sem descontar vidas.
* **Validação de entrada:** Verificação com `isalpha()` e checagem de tamanho para garantir que apenas uma letra válida por vez seja aceita.
* **Preenchimento posicional:** Uso de `enumerate()` para revelar todas as ocorrências de uma letra correta nas suas respectivas posições.
* **Loop de replay com limpeza de tela:** Opção ao final de cada rodada para iniciar uma nova partida limpando o terminal automaticamente (`os.system('cls')`)[cite: 3].

### 🚀 Como Executar
1. Certifique-se de ter o **Python 3** instalado em sua máquina.
2. Clone este repositório ou baixe o arquivo `app_2.py`[cite: 3].
3. No terminal, navegue até a pasta do projeto e execute[cite: 3]:

```bash
python app_2.py
```

---

<a id="en-english-version"></a>
## 🇺🇸 English Version

### 📖 About the Project
This is a classic command-line Hangman game developed in Python[cite: 3]. The player has 6 lives to guess a randomly selected secret word, tracking visual progress through ASCII art on every mistake while receiving real-time feedback on previously guessed letters[cite: 3].

### ✨ Features
* **Random word selection:** Picks a random word from a diverse built-in list (fruits, vegetables, animals, and objects) using `random.choice`.
* **Dynamic ASCII art:** Visually renders the 7 hangman stages as remaining lives decrease from 6 down to 0.
* **Guessed letters tracking:** Stores and displays all letters guessed during the current round, preventing duplicate guesses without penalizing the player.
* **Input validation:** Uses `isalpha()` and length checks to ensure only a single valid alphabetic character is accepted per turn.
* **Positional letter reveal:** Uses `enumerate()` to uncover every occurrence of a guessed letter in its exact position(s).
* **Replay loop with screen clearing:** Option at the end of each match to start a new game while automatically clearing the console (`os.system('cls')`)[cite: 3].

### 🚀 How to Run
1. Make sure you have **Python 3** installed on your machine.
2. Clone this repository or download the `app_2.py` file[cite: 3].
3. Open your terminal, navigate to the project folder, and run[cite: 3]:

```bash
python app_2.py
```
