class Carro:
    def __init__(self, marca, modelo, placa, valor_diaria):
        self.__marca = marca
        self.__modelo = modelo
        self.__placa = placa
        self.__valor_diaria = valor_diaria
        self.__quilometragem = 0
        self.__disponivel = True

    @property
    def marca(self):
        return self.__marca
    @marca.setter
    def marca(self, nova_marca):
        self.__marca = nova_marca

    @property
    def modelo(self):
        return self.__modelo
    @modelo.setter
    def modelo(self, novo_modelo):
        self.__modelo = novo_modelo

    @property
    def placa(self):
        return self.__placa
    @placa.setter
    def placa(self, nova_placa):
        self.__placa = nova_placa

    @property
    def valor_diaria(self):
        return self.__valor_diaria
    @valor_diaria.setter
    def valor_diaria(self, novo_valor):
        if novo_valor > 0:
            self.__valor_diaria = novo_valor
        else:
            print("Valor da diária deve ser positivo!")

    @property
    def quilometragem(self):
        return self.__quilometragem

    @property
    def disponivel(self):
        return self.__disponivel

    def exibir(self):
        print(f"Marca: {self.__marca}")
        print(f"Modelo: {self.__modelo}")
        print(f"Placa: {self.__placa}")
        print(f"Valor da diária: R$ {self.__valor_diaria:.2f}")
        print(f"Quilometragem: {self.__quilometragem} km")
        if self.__disponivel:
            print("Status: Disponível")
        else:
            print("Status: Alugado")

    def alugar(self):
        if self.__disponivel:
            self.__disponivel = False
            print("Carro alugado com sucesso!")
        else:
            print("Erro: Carro não está disponível para aluguel.")

    def devolver(self, nova_quilometragem):
        if not self.__disponivel:
            if nova_quilometragem > self.__quilometragem:
                self.__quilometragem = nova_quilometragem
                self.__disponivel = True
                print(f"Devolução realizada. Nova quilometragem: {self.__quilometragem} km")
            else:
                print("Erro: A nova quilometragem deve ser maior que a atual!")
        else:
            print("Erro: Carro não está alugado.")