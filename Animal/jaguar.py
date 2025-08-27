from Animal.animal import Animal

class Jaguar (Animal):

    # Contructor
    def __init__(self, Nombre):
        # Inicializar contructor clase padre
        super().__init__("Mamifero", "Jaguar", Nombre)
    

    # Implementar metodo abstracto
    def sonido_Animal(self):
        print("GRRrrrr !!!!")