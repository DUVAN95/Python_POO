from Animal.animal import Animal

class Rana (Animal):

    # Contructor
    def __init__(self, Nombre):
        # Inicializar contructor clase padre
        super().__init__("Anfibio", "Rana", Nombre)
    

    # Implementar metodo abstracto
    def sonido_Animal(self):
        print("Ruanacc ruanac")