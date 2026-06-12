# CAGHR
# Fundamentos de POO en Python

# Se crea una clase llamada perro
class Perro:
    # Metodo devuelve el sonido
    # Devuelve el caracteristico sonido del perro.
    def sonido(self):
        # Retorna la palabra Guau
        return "Guau"

# Se crea una clase llamada Gato.
class Gato:
    # Metodo sonido.
    # Tiene el mismo nombre que el metodo de la clase Perro.
    def sonido(self):
        # Retorna la palabra Miau.
        return "Miau"

# Se crea una lista llamada animales
# Dentro de la lista se almacenan objetos de diferentes clases.
animales = [Perro(), Gato()]

# Se recorre cada objeto almacenado en la lista.
for animal in animales:
    # Se ejecuta el metodo sonido() de cada objeto.
    # Dependiendo del objeto, el resultado sera diferente.
    print(animal.sonido())