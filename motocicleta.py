class Motocicleta:
    def __init__(self, marca, color, velocidad):
        self.marca = marca
        self.color = color
        self.velocidad = velocidad
    def acelerar(self):
     self.velocidad += 10
     print("La motocicleta", self.marca, "está acelerando.")
     print("Velocidad actual:", self.velocidad, "km/h")

    def frenar(self):
        self.velocidad -= 10
        print("La motocicleta está frenando.")
    # Crear dos objetos
moto1 = Motocicleta("Pulsar", "Negra", 0)
moto2 = Motocicleta("Yamaha", "Azul", 0)

# Utilizar los métodos
# Utilizar los métodos
moto1.acelerar()
moto2.acelerar()
moto1.frenar()
moto2.frenar()


