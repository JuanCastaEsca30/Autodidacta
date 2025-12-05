import os, re, time, math
from datetime import datetime

ruta = 'C:\\Users\\juane\\PycharmProjects\\Aprendizaje\\Dia 9 info\\Mi_Gran_Directorio'
patron = r'N\D{3}-\d{5}'
coincidencias = {}
numero_coincidencias = 0
fecha = datetime.today().strftime('%d-%m-%Y')

inicio = time.time()
print('Iniciando búsqueda...')
for carpeta, subcarpeta, archivo in os.walk(ruta):
    #print(carpeta.title())
    for sub in subcarpeta:
        #print(f'\t{sub}')
        pass
    for arch in archivo:
        texto = open(f'{carpeta}\\{arch}', 'r')
        busqueda = re.search(patron, ''.join(texto.readlines()))
        if busqueda:
            numero_coincidencias += 1
            coincidencias[arch] = busqueda.group()
final = time.time()
print('Búsqueda finalizada, estos son los resultados...')

tiempo_busqueda = final - inicio


print('-'*200)
print(f'Fecha de búsqueda: {fecha}\n\n'
      f'ARCHIVO\t\t\t\tNÚM_SERIE\n')
for llave in coincidencias:
    print(f'{llave}\t\t{coincidencias[llave]}')

print(f'Números encontrados: {numero_coincidencias} \nTiempo de búsqueda: {math.ceil(tiempo_busqueda)}\n')
print('-'*200)


