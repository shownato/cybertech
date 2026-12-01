radio.set_group(17)

def resposta_a():
    radio.send_string("AA")
    basic.show_string("A")
    basic.pause(3000)

def on_gesture_shake():
    radio.send_string("DD")
    basic.show_string("D")
    basic.pause(3000)

input.on_gesture(Gesture.SHAKE, on_gesture_shake)

def on_logo_pressed():
    radio.send_string("EE")
    basic.show_string("E")
    basic.pause(3000)

input.on_logo_event(TouchButtonEvent.PRESSED, on_logo_pressed)

def resposta_b():
    radio.send_string("BB")
    basic.show_string("B")
    basic.pause(3000)


while True:

    a = input.button_is_pressed(Button.A)
    b = input.button_is_pressed(Button.B)

    direita = input.is_gesture(Gesture.TILT_RIGHT)
    esquerda = input.is_gesture(Gesture.TILT_LEFT)

    if direita or esquerda:
        radio.send_string("CC")
        basic.show_string("C")
        basic.pause(3000)

    elif a:
        resposta_a()
        while input.button_is_pressed(Button.A):
            basic.pause(20)

    elif b:
        resposta_b()
        while input.button_is_pressed(Button.B):
            basic.pause(20)

    else:
        basic.show_leds("""
            . . . . .
            . . . . .
            . # # # .
            . . . . .
            . . . . .
        """)

    basic.pause(20)
