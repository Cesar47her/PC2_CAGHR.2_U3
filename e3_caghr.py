# CAGHR
# Fundamentos de Poo en Python

# Crear una clase llamada "Perro"
# La clase es una platilla para crear objetos de tipo perro
class Perro:
    # Se define el constructor de la clase.
    # Este metodo se ejecuta automaticamente cuando se crea un objeto.
    # self representa el objeto actual.
    # nombre recibe la raza del perro
    def __init__(self,nombre, raza):
        # Se crea el atributo nombre dentro del objeto.
        # self,nombre pertenece al objeto.
        # Se almacena el valor recibido en el parametro nombre.
        self.nombre = nombre
        # Se crea el atributo raza dentro del objeto.
        # self,nombre pertenece al objeto.
        # Se almacena el valor recibido en el parametro nombre.
        self.raza = raza

