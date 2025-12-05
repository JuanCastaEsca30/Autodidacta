def suma():
    n1 = int(input('Número 1: '))
    n2 = int(input('Número 2: '))
    print(n1 + n2)
    print('Gracias por sumar')

while True:
    try:
        suma()
    except ValueError:
        print('No puede ingresar letras')
    else:
        break
    finally:
        print('Fin del programa')