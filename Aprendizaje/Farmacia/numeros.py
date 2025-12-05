def generar_numero():
    for x in range(1, 100):
        yield x


"""
La función decorar_turno recibirá como argumento la función generador_turnos
así que el orden de ejecución será, imprimir 'Su turno es:', luego ejecutará la funcion, pasandole el departamento 
como argumento y por último, imprimirá 'Aguarde y será atendido.' 
"""


def decorar_turno(funcion):

    def decorador(departamento):
        print('Su turno es:')
        funcion(departamento)
        print('Aguarde y será atendido.')
    return decorador


@decorar_turno
def generador_turnos(departamento):

    if departamento == 'farmacia':
        print(f'F-{next(turno_farmacia)}')

    if departamento == 'perfumeria':
        print(f'P-{next(turno_perfumeria)}')

    if departamento == 'cosmética':
        print(f'C-{next(turno_cosmetica)}')


turno_farmacia = generar_numero()
turno_perfumeria = generar_numero()
turno_cosmetica = generar_numero()





