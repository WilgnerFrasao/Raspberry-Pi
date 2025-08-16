import machine

import utime

import urandom #biblioteca utilizada para gerar aleatoriedade

from ws2812 import WS2812 # importa a biblioteca para controlar os leds individualmente 

ws = WS2812(machine.Pin(28),12) # declara em que pino e quantos leds serão controlados

while True:
    
    for i in range(11,0,-1): #Itera no Anel de LEDs passando o valor(cor) do LED i para o LED i-1
        
        ws[i] = ws[i-1]
        
    ws[0] = int(urandom.uniform(0,0xFFFFFF)) # Define um valor de cor aleatorio para o LED 0

    
    
    ws.send()
    
    utime.sleep_ms(1000)