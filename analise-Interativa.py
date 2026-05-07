tupla = ()
quantidade = 0
a = int(input('Digite um número: '))
b = int(input('Digite outro número: '))
c = int(input('Digite mais um número: '))
d = int(input('Digite o último número: '))
tupla = (a, b, c, d)
if 9 in tupla:
    quantidade += 1
pares = len([x for x in tupla if x % 2 == 0])
print(f'''Você digitou os valores: {tupla}
O valor 9 apareceu {quantidade} vez(es)''')
if 3 in tupla:
    print(f'O valor 3 apareceu na {tupla.index(3)+1}ª posição')
else:
    print('O valor 3 apareceu nenhuma vez')
print(f'Os valores pares digitados foram {pares}')