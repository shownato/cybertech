radio.set_group(17)

ultimo = ""

def ler_controle():
    global ultimo
    a = input.button_is_pressed(Button.A)
    b = input.button_is_pressed(Button.B)
    comando = ""
    if a and b:
        comando = "P0"
    elif a:
        comando = "E0"
    elif b:
        comando = "D0"
    elif ultimo == "E0" or ultimo == "D0":
        comando = "P0"

    if comando != ultimo:
        ultimo = comando
        if comando != "":
            radio.send_string(comando)

    basic.pause(20)

basic.forever(ler_controle)
