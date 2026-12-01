# Missão Controlada · Anexo I

## Pista virtual de treino

A [pista Missão Conexão](pista-de-treino/index.html) tem três modos de arena. Baixe o HTML e abra no Chrome ou Edge. Use as setas para dirigir, Shift para velocidade maior, Espaço para parar e os botões na tela para responder de A a E.

Para usar os controles físicos, abra as instruções do receptor dentro da página. O programa da pista recebe os comandos por rádio e os encaminha ao computador por USB. Use uma das três placas como receptora temporária e teste os transmissores em etapas. O receptor de LEDs da equipe também pode ser usado para conectar à pista.

Crie um projeto Python no MakeCode por placa. Todos usam o grupo 17.

| Placa | Programa | Comandos |
|---|---|---|
| 1 | [Movimento](01-movimento.py) | A avança e B dá ré. Segure por 600 ms para acelerar. Soltar ou apertar A+B envia parada. |
| 2 | [Giro](02-giro.py) | A gira à esquerda e B gira à direita. Soltar ou apertar A+B envia parada. |
| 3 | [Respostas](03-respostas.py) | A e B enviam as letras correspondentes. Inclinar envia C, sacudir envia D e tocar o logo envia E. |
| 4 | [Receptor USB e LEDs](receptor-leds.py) | Encaminha os comandos do rádio para a pista pelo cabo USB e mostra os comandos nos LEDs. |

Com três placas, use uma como receptora e teste os transmissores em etapas. Para a prova, use o grupo indicado pela organização.

## Teste com o receptor do Anexo III

O [receptor de LEDs da equipe](receptor-leds.py) está em Python do MakeCode. Ele recebe os comandos no grupo 17, mostra movimentos e respostas de A a E no micro:bit e encaminha os comandos pela USB à pista virtual.

O [simulador da organização](https://makecode.microbit.org/_di7HECTcVXhq) recebe texto no grupo 1 e mostra o comando nos LEDs. Para testar com o simulador da organização, configure os transmissores no grupo 1. O receptor usa sete mensagens de movimento ou parada e cinco mensagens de resposta.

Com as três placas da equipe, use temporariamente a placa 3 como receptora para testar movimento e giro. Depois, use a placa 1 como receptora e grave Respostas na placa 3 para testar as cinco letras. Ao terminar, restaure Movimento na placa 1. Confira frente e ré nas duas velocidades, os dois sentidos de giro e a parada com A+B. Na prova, as três placas da equipe funcionam como transmissoras e a organização fornece o robô receptor.

[Guia dos dois desafios](../GUIA-DOS-DESAFIOS.md) · [Protótipo de treino](prototipo-de-treino/)
