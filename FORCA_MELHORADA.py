import random
import os


print('Seja bem vindo ao jogo da forca')

# cria uma lista de palavras que serão sorteadas
palavras = ['animal', 'computação', 'sala', 'jogo', 'laranja', 'teclado', 'piano', 'violão']
forca = ['  O', '  O\n  |', '  O\n -|', '  O\n -|-\n', '  O\n -|-\n /', '  O\n -|-\n / \\']
Haste_forca = '__|__'
palavra_sorteada = random.choice(palavras)
palavra_escondida = '_' *len(palavra_sorteada)
chances = len(forca)
letras_chutadas = []
letra = ''
ganhou = False


# [expressão if condição else outra_expressão for item in sequência]

def atualiza_forca(a):
    print(Haste_forca)
    print(forca[int(len(forca) - a -1)], end='')

while True:

    if chances < len(forca):
        (atualiza_forca(chances))
    print("\n\n" + palavra_escondida)

    letra = input('Digite uma letra: ')

    if letra in letras_chutadas:
        print('Você já chutou essa letra. Tente outra letra.')
        atualiza_forca(chances)

    if letra in palavra_sorteada:
              print("\n" * 10) #não existe comando de limpar a tela então precisei fazer isso que tem um efeito parecido
              palavra_escondida = ''.join(letra if letra == palavra_sorteada[indice]
                                               else palavra_escondida[indice]
                                               for indice in range(len(palavra_sorteada)))
              letras_chutadas.append(letra)
              if palavra_escondida == palavra_sorteada:
                  ganhou= True
                  break

    if letra not in palavra_sorteada:
        chances = chances - 1
        if chances == 0 : break
        print(f'Letra não encontrada, você tem mais {chances} chutes.\n')



if ganhou == True:
    print(f'Parabéns você acertou! {palavra_sorteada}')
else: print(f'\n\n    Seus chutes acabaram. A palavra era {palavra_sorteada}')







