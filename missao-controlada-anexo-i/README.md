# Missão Controlada · Anexo I

## Pista virtual de treino

A [pista Missão Conexão](pista-de-treino/index.html) tem três modos de arena. Baixe o HTML e abra no Chrome ou Edge. Use as setas para dirigir, Shift para velocidade maior, Espaço para parar e os botões na tela para responder de A a E.

Para usar os controles físicos, abra as instruções do receptor dentro da página. O programa da pista recebe os comandos por rádio e os encaminha ao computador por USB. Use uma das três placas como receptora temporária e teste os transmissores em etapas. O receptor de LEDs da equipe também pode ser usado para conectar à pista.

Crie três projetos no MakeCode. Na aba JavaScript, cole um arquivo por projeto e grave cada projeto em seu próprio micro:bit. Identifique as placas como Movimento, Giro e Respostas.

| Placa da equipe | Programa para a prova |
|---|---|
| Micro:bit 1 | [Movimento](01-movimento.ts) |
| Micro:bit 2 | [Giro](02-giro.ts) |
| Micro:bit 3 | [Respostas](03-respostas.ts) |

| Programa | Botões e comandos |
|---|---|
| [01 · Movimento](01-movimento.ts) | A envia frente lenta (F0), B envia frente rápida (F1). Com Roll abaixo de −35°, A envia ré lenta (R0) e B envia ré rápida (R1). A+B envia parada (P0). |
| [02 · Giro](02-giro.ts) | A envia esquerda (E0), B envia direita (D0) e A+B envia parada (P0). |
| [03 · Respostas](03-respostas.ts) | A muda a letra exibida. B envia a escolha (AA, BB, CC, DD ou EE). |

Use o grupo de rádio 17 para treino. Na prova, troque o número em `radio.setGroup(17)` nos três programas pelo grupo informado pela organização. O robô oficial recebe os comandos.

Os três programas passaram na compilação com MakeCode para micro:bit 9.1.2 e na conferência das mensagens com entradas simuladas. A recepção por rádio ainda precisa ser testada com o robô oficial.

## Teste com o receptor do Anexo III

O [receptor de LEDs da equipe](receptor-leds.py) está em Python do MakeCode. Ele recebe os comandos no grupo 17, mostra movimentos e respostas de A a E no micro:bit e encaminha os comandos pela USB à pista virtual.

O [simulador da organização](https://makecode.microbit.org/_di7HECTcVXhq) recebe texto no grupo 1 e mostra o comando nos LEDs. Para testar com o simulador da organização, configure os transmissores no grupo 1. Os três transmissores foram conferidos com o código desse receptor em um teste de software. As 12 mensagens distintas acionaram os sete padrões de movimento ou parada e as cinco letras esperadas.

Com as três placas da equipe, use temporariamente a placa 3 como receptora para testar movimento e giro. Depois, use a placa 1 como receptora e grave Respostas na placa 3 para testar as cinco letras. Ao terminar, restaure Movimento na placa 1. Confira frente e ré nas duas velocidades, os dois sentidos de giro e a parada com A+B. Na prova, as três placas da equipe funcionam como transmissoras e a organização fornece o robô receptor.

[Guia dos dois desafios](../GUIA-DOS-DESAFIOS.md) · [Protótipo de treino](prototipo-de-treino/)
