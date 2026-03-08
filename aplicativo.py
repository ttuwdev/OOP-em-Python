from modelos.restaurante import Restaurante

restaurante_ideia = Restaurante('Ideia', 'Cafeteria')
restaurante_sushimi = Restaurante('Sushimi A hola', 'Japan')
restaurante_orost = Restaurante('Orost', 'Frutos do Mar')
restaurante_ideia.receber_avaliacao('Arthur', 10)
restaurante_sushimi.receber_avaliacao('Tiago', 7)

def main():
    Restaurante.listar_restaurantes()

if __name__ =='__main__':
    main()