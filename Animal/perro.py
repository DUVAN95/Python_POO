from Animal.animal import Animal

class Perro (Animal):

    def __init__(self, Nombre):

        #Inicializacion Contructor clase Padre.
        super().__init__("Mamifero", "Perro", Nombre )
    
    #Implementacion metodo abstracto
    def sonido_Animal(self):
        print("Guau !!!")

