## ////////////////////////////////////////////////////////////////
# Clase Concreta: Una clase normal con atributos y metodos implementados

from Persona.organo import Organo

class Persona ():

    def __init__(self, Nombre):
        self.Nombre = Nombre
        
        # Agregacion: Varaible para guardar referencia de objetos Animal
        self.Mascotas = []

        # Composicion: composicion fuerte: Si la persona se destruye, se destruye el organo. 
        self.organo = Organo("Corazon", "Bombear sangre")

        # Asociacion: 
        self.Animal_Favorito = None
    
    # Agregacion: Guarda referencia de objetos Animal
    def comprar_Mascota(self, Animal):
        print("Has comprado un@: "+ Animal.Especie)
        self.Mascotas.append(Animal)

    # Dependencia: No guarda Referencia del Objeto Animal, solo es temporal.
    def describir_Animal_Visto_En_La_Calle(self, Animal):
        print("Estoy en la calle viendo un@: " + Animal.Especie)

    # Asociacion: Referencia a un objeto Animal, pero no lo posee.
    def Definir_Animal_Favorito(self, Animal):
        self.Animal_Favorito = Animal

    ## Ejemplo Asociacion:   La persona no tiene al Jaguar, ni hace parte de su composicion,
    #                        solo hace referencia. (Es una relacion conceptual, no esstructural)
    #  
    # Jaguar = Animal("Mamifero", "Jaguar", None)
    # persona.Definir_Animal_Favorito(Jaguar)
