# CAGHR
# Fundamentos de la clase Poo
# Se crea una clase llamada carro
class Carro:
    # Constructor de la clase
    # Se ejecuta automaticamente al crear un objeto
    def __init__(self, marca, modelo):
        # Se crea el atributo de marca
        # y se guarda el valor recibido en el parametro marca
        self.marca = marca
        # Se crea el atributo de modelo
        # y se guarda el valor recibido en el parametro modelo
        self.modelo = modelo

# Se crea un objeto llamado Mi_Carro
# La marca sera toyota y el modelo sera Corolla
mi_carro = Carro("Toyota", "Corolla")

# Se imprime el atributo marca del objeto mi_carro
print(mi_carro.marca)
# Se imprime el atributo modelo del objeto mi_carro
print(mi_carro.modelo)

