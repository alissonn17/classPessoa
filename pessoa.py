class Pessoa:
    def __init__(self, name, age, height):
        self.name = name
        self.age = age
        self.height = height

    def dataPessoa(self):
        return "Individuo de nome " + str(self.name) + ", idade " + str(self.age) + " e altura " + str(self.height) + "m."

Nolan = Pessoa("Nolan", 26, 1.78)

print(Nolan.dataPessoa())