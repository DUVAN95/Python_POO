# ////////////////////////////////////////////////////////
# /////// Clase Abstracta.

from abc import ABC, abstractmethod

class Animal(ABC):

    # Contructor
    def __init__(self, Tipo_Especie, Especie, Nombre):

        #Atributos
        self.Tipo_Especie = Tipo_Especie
        self.Especie = Especie
        self.Nombre = Nombre
    
    #Metodo abstracto
    @abstractmethod
    def sonido_Animal(self):
        pass

    def Descripcion(self):
        print("La especie de anilaque soy es: " + self.Especie)

