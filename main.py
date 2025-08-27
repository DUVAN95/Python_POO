from Persona.persona import Persona
from Animal.perro import Perro
from Animal.gato import Gato
from Animal.rana import Rana
from Animal.jaguar import Jaguar

def main():

    persona = Persona("Andres")

    ## Animales en Adopcion
    perro = Perro("Tony")
    gato = Gato("Michi")

    ## Composicion
    print("persona compuesta de : " + persona.organo.Nombre + " con Funcion: " + persona.organo.Funcion)

    ## Agregacion
    persona.comprar_Mascota(perro)
    persona.comprar_Mascota(gato)
    print("La peprsona tiene las siguientes mascotas: ")
    for Mascota in persona.Mascotas:
        print("         * " + Mascota.Especie)

    ## Asociacion
    jaguar = Jaguar(None)
    persona.Definir_Animal_Favorito(jaguar)
    print("El animal avorito es: " + persona.Animal_Favorito.Especie)

    ## Dependencia
    rana = Rana("Rene")
    persona.describir_Animal_Visto_En_La_Calle(rana)


if __name__ == "__main__":
    main()

