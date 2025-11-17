n1 = int(input('Digite um numero e descubra se ele e primo: '))
for c in range(1,n1+1):
    if n1 % c == 0:
        print('\033[33m', end='')
    else:
        print('\033[31m', end='')
        print(f'{c}', end='')