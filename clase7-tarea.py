class Pajaro:
    pass

paloma= Pajaro()

print(paloma)
print(type(paloma))

gallina=Pajaro()
print(gallina)

print(type(gallina))


class Pajaro():
    alas = True
    def __init__(self, color, especie):
        self.color=color
        self.especie=especie

mi_pajaro = Pajaro("negro","tucan")

print(f"Mi pajaro es un {mi_pajaro.especie} y es de color {mi_pajaro.color}")

print(mi_pajaro.especie)



class Pajaro():

    alas = True

    def __init__(self, color, especie):
        self.color = color
        self.especie = especie

    def piar(self):
        print('pio')

    def volar(self, metros):
        print(f"El pajaro {self.especie} ha volado {metros} metros")




mi_pajaro = Pajaro("negro", "tucan")


mi_pajaro.piar()
mi_pajaro.volar(500)

print(f"Mi pajaro es un {mi_pajaro.especie} y es de color {mi_pajaro.color}")




# Práctica Clases 1
# Crea una clase llamada Personaje y a continuación, crea un objeto a partir de ella, por ejemplo: harry_potter



# Práctica Clases 2
# Crea una clase llamada Dinosaurio, y tres instancias a partir de ella: velociraptor, tiranosaurio_rex y braquiosaurio .



# Práctica Clases 3
# Crea una clase llamada PlataformaStreaming y crea los siguientes objetos a partir de ella: netflix, hbo_max, amazon_prime_video



# Práctica Clases 3
# Crea una clase llamada PlataformaStreaming y crea los siguientes objetos a partir de ella: netflix, hbo_max, amazon_prime_video


#-----------------------------------------------------------------------------------
#Atributos


aguila=Pajaro("blanca","aguila")

print(f"mi pajaro es un {aguila.especie} de color {aguila.color}")
