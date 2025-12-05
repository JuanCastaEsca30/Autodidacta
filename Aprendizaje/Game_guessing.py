import random

i = 0
vidas = 5
numero = random.randint(0, 100)

while i < 1:
    respuesta = int(input('Ingrese un número '))
    print(f'Te quedan {vidas} vidas.')

    if respuesta == numero:
        print(f'Felicidades, adivinaste el número {numero}')
        break

    if respuesta < numero:
        print('El número que ingresaste es muy bajo\n-----------------------------------------------------')

    if respuesta > numero:
        print('El número que ingresaste es muy alto\n-----------------------------------------------------')

    if vidas == 0:
        print(f'Lástima, no lograste adivinar el número: {numero} :(')

    vidas -= 1