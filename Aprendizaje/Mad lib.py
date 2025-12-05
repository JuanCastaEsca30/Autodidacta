historia = 'Érase una vez una joven _____ que llevaba un cubo de _____ en _____ _____ , camino al mercado para venderla. Durante el camino, la _____ joven iba imaginando lo que podría lograr conseguir. Pensó que en primer lugar y con el _____ de la venta compraría un canasto de _____ , los cuales le permitiría montar una pequeña _____'
palabras = historia.split(' ')

contador = 0
constructo = []



for palabra in palabras:
    contador += 1
    if contador > 24:
        constructo.append('\n')
        contador = 0



    if palabra == '_____':

        print(' '.join(palabras))
        fragmento = ' '.join(constructo)
        respuesta = input(f'\n\n{fragmento} ')
        constructo.append(respuesta)
        palabras[contador-1] = respuesta

        if len(constructo) >= len(palabras):
            fragmento = ' '.join(constructo)
            print(f'\n\n{'-'*250}\n{fragmento}\n Fin de la historia :>\n{'-'*250}')

        continue




    constructo.append(palabra)
