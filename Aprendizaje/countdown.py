def cuenta_atras(inicio, fin):
    inicio = inicio * 1000
    fin = fin * 1000

    while fin >= inicio:
        fin -= 1
        if fin % 1000 == 0:
            print(fin/1000)

cuenta_atras(0, 10)