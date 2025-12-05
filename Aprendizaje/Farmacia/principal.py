import numeros



while True:
    try:
        input('Pulse "Enter" para generar un número')
        print('¿Qué departamento desea visitar?\n'
              '1.-Farmacia\n'
              '2.-Perfumeria\n'
              '3.-Cosmética\n'
              '4.-Debug (Abandonar programa)')
        respuesta = int(input())

        if respuesta == 1:
            numeros.generador_turnos('farmacia')

        if respuesta == 2:
            numeros.generador_turnos('perfumeria')

        if respuesta == 3:
            numeros.generador_turnos('cosmética')

        if respuesta == 4:
            break

        if respuesta not in range(1, 4):
            print('Departamento no encontrado')
    except ValueError:
        print('Valor no válido, favor de ingresar solo números')

