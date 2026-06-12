# CAGHR
# Fundamentos de POO en Python

# Se crea una clase llamada Persona.
# La clase sirve como plantilla para crear objetos.
class Persona:

    # Se define un metodo llamado saludar.
    # self representa al objeto que ejecuta el metodo.
    # nombre es un parámetro que recibirá información cuando el metodo sea llamado.
    def saludar(self, nombre):

        # Se muestra un mensaje en pantalla.
        # La f antes de las comillas indica una f-string.
        # Permite insertar el valor de la variable nombre dentro del texto.
        print(f"Hola, {nombre}")

# Se crea un objeto llamado p a partir de la clase Persona.
p = Persona()

# El objeto p ejecuta el metodo saludar().
# Se envía el valor "Ana" como argumento al parámetro nombre.
p.saludar("Ana")