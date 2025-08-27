from Animal.animal import Animal

class Gato(Animal):

    # Contructor
    def __init__(self, Nombre):

        #inicializar contructor Clase Padre
        super().__init__("Mamifero", "Gato", Nombre)
    

    # Implementar metodos abstractos
    def sonido_Animal(self):
        print("Miauuuu !!!")