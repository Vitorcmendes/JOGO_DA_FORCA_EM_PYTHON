# lambda é uma função enxuta que executa apenas uma expressão
x = lambda a: a*4
print(x(3))

#List comprehension
# segue esse padrão [expressão if condição else outra_expressão for item in sequência]
#List comprehension é uma sintaxe curta que cria uma nova lista
# a partir de uma lista já existente. Exemplo:

animais = ['cachorro', 'gato', 'tartaruga', 'girafa']
novaLista=[]
for animal in animais:
    if 't' in animal:
        novaLista.append(animal)
print(novaLista) #precisaria fazer todo este bloco para adicionar a nova lista os animais com letra T

#mas poderia ser escrito assim
novaLista=[animal for animal in animais if 'g' in animal]
print(novaLista)

#outro exemplo
novaLista2 = [numero for numero in range(10) if numero%2==0]
print(novaLista2)
