class Veiculo:
    def __init__(self, ano_fabricacao, preco_vei):
        self.ano_fabricacao = ano_fabricacao
        self.preco_vei = preco_vei

    def calcular_imposto(self):
        return self.preco_vei * 0.1 

class Carro(Veiculo):
    def __init__(self, ano_fabricacao, preco_vei, modelo ):
        super().__init__(ano_fabricacao, preco_vei)
        self.modelo = modelo

    def calcular_desconto(self, ):
        return self.preco_vei * 0.95
        
class Moto(Veiculo):
    def __init__(self, ano_fabricacao, preco_vei, cilindrada):
        super().__init__(ano_fabricacao, preco_vei)
        self.cilindrada = cilindrada
    
    def calcular_imposto_moto(self):
        return self.preco_vei * 0.05
    
    
carro1 = Carro(ano_fabricacao = 2017, preco_vei = 100000 ,modelo = 'HB20')
moto1 = Moto(ano_fabricacao = 2019, preco_vei = 10000, cilindrada = 750)

print("Ano Fabricação: ", carro1.ano_fabricacao)
print("Ano Fabricação: ", moto1.ano_fabricacao)

print("Preço do veiculo: ", carro1.preco_vei)
print("Preço do veiculo: ", moto1.preco_vei)

print("modelo: ", carro1.modelo)
print("cilindrada: ", moto1.cilindrada)

print("Imposto do Carro Normal: ", carro1.calcular_imposto())
print("Imposto da Moto Normal :", moto1.calcular_imposto())

print("Desconto do Carro :", carro1.calcular_desconto())
print("Calcula imposto da moto ;",  moto1.calcular_imposto_moto())

    
