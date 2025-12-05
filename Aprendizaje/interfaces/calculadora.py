from tkinter import *
from random import randint

root = Tk()
root.config(bg='#aaa')
root.title('Calculadora')
#root.geometry('640x480')

operacion = Entry(root, width=40, borderwidth=5)
operacion.grid(column=0, row=0, columnspan=3)

numeros = []



def showValue():
    valor = operacion.get()
    valueLabel = Label(root, text=f'El numero es: {valor}')
    valueLabel.grid(column=0, row=3)

valueTestButton = Button(root, text='Mostrar valor', command=showValue)
valueTestButton.grid(column=1, row=6)

def addText(valor):

    operacion.insert(END, valor)



def clearEverything():
    operacion.delete(0, END)
    numeros.clear()

def resultado(lastNum):
    lastNum = int(lastNum)
    print(type(lastNum))
    tempNum = 0
    tipoOperacion = ''


    numeros.append(lastNum)
    operacion.delete(0, 9999)

    for num in numeros:
        print(num)

        if num == '+':
            tipoOperacion = 'suma'
            continue

        if num == '-':
            tipoOperacion = 'resta'
            continue

        if num == '*':
            tipoOperacion = 'multiplicacion'
            continue

        if num == '/':
            tipoOperacion = 'division'
            continue

        if not tipoOperacion:
            if isinstance(num, int):
                print('ola')
                tempNum += num
                print(tempNum)

        if tipoOperacion == 'suma':
            tempNum += num

        if tipoOperacion == 'resta':
            tempNum -= num

        if tipoOperacion == 'multiplicacion':
            tempNum *= num

        if tipoOperacion == 'division':
            tempNum /= num
    operacion.insert(0, tempNum)
    numeros.clear()

    #operacion.insert(0, 5)

def sumar(valor):
    numeros.append(int(valor))
    numeros.append('+')
    print(numeros)

    operacion.delete(0, 9999)


def restar(valor):
    numeros.append(int(valor))
    numeros.append('-')
    print(numeros)

    operacion.delete(0, 9999)


def multiplicar(valor):
    numeros.append(int(valor))
    numeros.append('*')
    print(numeros)

    operacion.delete(0, 9999)


def dividir(valor):
    numeros.append(int(valor))
    numeros.append('/')
    print(numeros)

    operacion.delete(0, 9999)
#lo siguiente que estoy a punto de hacer no es recomendable pero como no conozco un mejor metodo para añadir botones y cada uno tenga su propio valor, lo haré así
boton7 = Button(root, text='7', command=lambda : addText(7), width=10, height=5)
boton8 = Button(root, text='8', command=lambda : addText(8), width=10, height=5)
boton9 = Button(root, text='9', command=lambda : addText(9), width=10, height=5)

boton4 = Button(root, text='4', command=lambda : addText(4), width=10, height=5)
boton5 = Button(root, text='5', command=lambda : addText(5), width=10, height=5)
boton6 = Button(root, text='6', command=lambda : addText(6), width=10, height=5)


boton1 = Button(root, text='1', command=lambda : addText(1), width=10, height=5)
boton2 = Button(root, text='2', command=lambda : addText(2), width=10, height=5)
boton3 = Button(root, text='3', command=lambda : addText(3), width=10, height=5)

boton0 = Button(root, text='0', command=lambda : addText(0), width=10, height=5)
botonCE = Button(root, text='CE', command=clearEverything, width=10, height=5)
botonResultado = Button(root, text='=', command=lambda :resultado(operacion.get()), width=10, height=5)

botonSuma = Button(root, text='+', command=lambda : sumar(operacion.get()), width=10, height=5)
botonResta = Button(root, text='-', command=lambda : restar(operacion.get()), width=10, height=5)
botonMultiplicacion = Button(root, text='*', command=lambda : multiplicar(operacion.get()), width=10, height=5)
botonDivision = Button(root, text='/', command=lambda : dividir(operacion.get()), width=10, height=5)


boton9.grid(column=2, row=1)
boton7.grid(column=0, row=1)
boton8.grid(column=1, row=1)

boton4.grid(column=0, row=2)
boton5.grid(column=1, row=2)
boton6.grid(column=2, row=2)

boton1.grid(column=0, row=3)
boton2.grid(column=1, row=3)
boton3.grid(column=2, row=3)

boton0.grid(column=0, row=4)
botonCE.grid(column=1, row=4)
botonResultado.grid(column=2, row=4)

botonSuma.grid(column=0, row=5)
botonResta.grid(column=1, row=5)
botonMultiplicacion.grid(column=2, row=5)

botonDivision.grid(column=0, row=6)

root.mainloop()