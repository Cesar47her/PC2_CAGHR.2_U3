# CAGHR
# Fundamentos de POO en Python

# Se crea una clase llamada Perro.
# La clase es una plantilla para crear objetos de tipo Perro.
class Perro:

    # Se define un metodo llamado ladra.
    # Un metodo es una función que pertenece a una clase.
    # self representa al objeto que ejecutará el metodo.
    def ladra(self):

        # Muestra en pantalla el sonido que hace el perro.
        print("Guau")


# Se crea un objeto llamado mi_perro
# a partir de la clase Perro.
mi_perro = Perro()

# El objeto mi_perro ejecuta el metodo ladra().
# Al ejecutarse, se mostrará el mensaje "Guau".
mi_perro.ladra()