import random

class Persona:
    def __init__(self, nombre, apellido):
        self.nombre = nombre
        self.apellido = apellido

class Cliente(Persona):

    def __init__(self, nombre, apellido, numero_cuenta, balance):
        super().__init__(nombre, apellido)
        self.numero_cuenta = numero_cuenta
        self.balance = balance

    def __str__(self):
        return f'Nombre: {self.nombre} {self.apellido}, número de cuenta: #{self.numero_cuenta}, saldo: ${self.balance}'

    def depositar(self, deposito):
        print(f'Se han ingresado ${deposito} a su cuenta.')
        self.balance += deposito

    def retirar(self, retiro):
        if retiro > self.balance:
            print(f'Su retiro de: ${retiro} excede su saldo de: ${self.balance}')
        else:
            self.balance -= retiro

i = 0

usuario = Cliente(input('Ingresa tu nombre: '),
                  input('Ingresa tu nombre: '),
                  random.randint(1,999),
                  0)

print(usuario)

while i < 1:

    accion = input(f'{'-'*250}\n¿Qué desea hacer {usuario.nombre}? \n 1.-Consultar cuenta \n 2.-Depositar a su cuenta \n 3.-Retirar de su cuenta\n 4.-Cerrar programa\n{'-'*250}\n')
    if not accion.isdigit():
        print(f'Su respuesta {accion} no es válida')
        continue

    accion = int(accion)

    if accion == 1:
        print(usuario)
        continue

    if accion == 2:
        cantidad = input('¿Cuánto dinero desea depositar? ')

        if not cantidad.isdigit():
            print('Error, tipo de dato incorrecto')
            continue


        if cantidad.isdigit():
            cantidad = int(cantidad)
            usuario.depositar(cantidad)
            continue

    if accion == 3:

        if usuario.balance <= 0:
            print('Error, no puedes retirar de tu cuenta si no tienes saldo')
            continue

        cantidad = input('¿Cuánto dinero desea retirar? ')

        if not cantidad.isdigit():
            print('Error, tipo de dato incorrecto')
            continue

        if cantidad.isdigit():
            cantidad = int(cantidad)
            usuario.retirar(cantidad)
            continue

    if accion == 4:
        print('Cerrando programa')
        i+=1
        break

    else:
        print('Eso no es una acción válida')