radio.set_group(1)

def gira_anti_horario():
    basic.show_leds("""
        . . # . .
        . # . . .
        # . . . .
        . # . . .
        . . # . .
        """)
def mostra_resposta(resposta: str):
    basic.show_string(resposta)
def re(velocidade: number):
    if velocidade == 1:
        basic.show_leds("""
            # . . . #
            . # . # .
            # . # . #
            . # . # .
            . . # . .
            """)
    if velocidade == 0:
        basic.show_leds("""
            . . . . .
            . . . . .
            # . . . #
            . # . # .
            . . # . .
            """)

def on_received_string(receivedString):
    serial.write_line(receivedString)
    if receivedString == "F1":
        frente(1)
    if receivedString == "F0":
        frente(0)
    if receivedString == "R1":
        re(1)
    if receivedString == "R0":
        re(0)
    if receivedString == "P0":
        parar()
    if receivedString == "E0":
        gira_anti_horario()
    if receivedString == "D0":
        gira_horario()
    if receivedString == "AA":
        mostra_resposta("A")
    if receivedString == "BB":
        mostra_resposta("B")
    if receivedString == "CC":
        mostra_resposta("C")
    if receivedString == "DD":
        mostra_resposta("D")
    if receivedString == "EE":
        mostra_resposta("E")
radio.on_received_string(on_received_string)

def frente(velocidade2: number):
    if velocidade2 == 1:
        basic.show_leds("""
            . . # . .
            . # . # .
            # . # . #
            . # . # .
            # . . . #
            """)
    if velocidade2 == 0:
        basic.show_leds("""
            . . # . .
            . # . # .
            # . . . #
            . . . . .
            . . . . .
            """)
def parar():
    basic.show_leds("""
        . . . . .
        . # # # .
        . # . # .
        . # # # .
        . . . . .
        """)
def gira_horario():
    basic.show_leds("""
        . . # . .
        . . . # .
        . . . . #
        . . . # .
        . . # . .
        """)
radio.set_group(1)
parar()
