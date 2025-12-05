class contacto:
    def __init__(self, nombre='ninguno', edad=0, numero=0):
        self.nombre = nombre
        self.edad = edad
        self.numero = numero

    def saludar(self):
        print(f'Mi nombre es: {self.nombre}, tengo {self.edad} años y mi número es {self.numero}')

class Car:
    def __init__(self, color='blanco', mileage=0):
        self.color = color
        self.mileage = mileage

    def __str__(self):
        return f'The {self.color} car has {self.mileage} miles.'

class Bike(Car):
    def __str__(self):
        return f'The {self.color} bike has {self.mileage} miles.'




green_bike = Bike('green', 34)

blue_car = Car('blue', 20548)
red_car = Car('red', 10000)

print(blue_car)
print(red_car)
print(green_bike)

pedro = contacto('Pedro', 32, 9876543210)

pedro.saludar()