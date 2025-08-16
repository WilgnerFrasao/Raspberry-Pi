import machine #importa a biblioteca "machine": usada para gereciar os GPIO's

import utime #importa a biblioteca "utime": usada para gerenciar o tempo

led = machine.PWM(machine.Pin(15)) # define o pino GP15 como saída PWM

led.freq(1000) # é usada para definir a frequência PWM

for brilho in range(0,65535,50): #define os valores de brilho do led (começa deligado,liga,decide a porcentagem do brilho)
    
    led.duty_u16(brilho)
    
    utime.sleep_ms(10)
    
led.duty_u16(0)