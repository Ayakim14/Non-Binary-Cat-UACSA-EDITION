import time

# Constantes
COMIDA = "comida"
CARINHO = "carinho"
TWITAR = "twitar"

# Status iniciais
fome = 50
felicidade = 50
energia = 50

# Tempo da última atualização
ultima_atualizacao = time.time()


def atualizar_status():
    global fome, felicidade, energia, ultima_atualizacao

    tempo_atual = time.time()
    tempo_passado = tempo_atual - ultima_atualizacao

    if tempo_passado >= 10:
        fome = max(0, fome - 10)
        felicidade = max(0, felicidade - 5)
        energia = max(0, energia - 8)
        ultima_atualizacao = tempo_atual
        print(f"\nStatus atualizados: Fome={fome}, Felicidade={felicidade}, Energia={energia}")


def acao(acao):
    global fome, felicidade, energia

    if acao == COMIDA and fome < 100:
        fome = min(100, fome + 30)
        print("🐱: Nhac nhac! Obrigade pela comida!")

    elif acao == CARINHO and felicidade < 100:
        felicidade = min(100, felicidade + 25)
        print("🐱: Purrr... Que mãozinha fofis!")

    elif acao == TWITAR and energia > 0:
        energia = max(0, energia - 15)
        felicidade = min(100, felicidade + 20)
        print("🐱: lACROU amigue! *twita anti Bolsonaro")

    else:
        print("🐱: Não quero fazer isso agora...")


def verificar_necessidades():
    if fome <= 20:
        print("🐱: Estou com fome!")
    if felicidade <= 20:
        print("🐱: Estou carente...")
    if energia <= 20:
        print("🐱: Estou cansade...")


# main loop
print("🐱 Bem-vinde ao 1° Gato Virtual Não-Binário de Pernambuco!")
print("Comandos: 'comida', 'carinho', 'twitar', 'sair'")

while True:
    atualizar_status()
    verificar_necessidades()

    comando = input("\nO que você quer fazer divx? ").lower().strip()

    if comando == "sair":
        print("🐱: Até mais! Obrigade pela companhia divx")
        break
    elif comando in [COMIDA, CARINHO, TWITAR]:
        acao(comando)
    else:
        print("Comando não reconhecido. Use: comida, carinho, brincar ou sair")