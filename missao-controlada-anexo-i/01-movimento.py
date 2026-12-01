radio.set_group(17)

ultimo = ""
inicio = 0
botao_anterior = 0

def ler_controle():
    global ultimo, inicio, botao_anterior
    a = input.button_is_pressed(Button.A)
    b = input.button_is_pressed(Button.B)
    botao = 0
    if a and b:
        botao = 3
    elif a:
        botao = 1
    elif b:
        botao = 2

    agora = input.running_time()
    if botao != botao_anterior:
        inicio = agora
        botao_anterior = botao

    comando = ""
    if botao == 1:
        comando = "F1" if agora - inicio >= 600 else "F0"
    elif botao == 2:
        comando = "R1" if agora - inicio >= 600 else "R0"
    elif botao == 3 or ultimo == "F0" or ultimo == "F1" or ultimo == "R0" or ultimo == "R1":
        comando = "P0"

    if comando != ultimo:
        ultimo = comando
        if comando != "":
            radio.send_string(comando)

    basic.pause(20)

basic.forever(ler_controle)
