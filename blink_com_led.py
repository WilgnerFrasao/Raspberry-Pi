import machine #importa a biblioteca "machine": usada para gereciar os GPIO's
import utime #importa a biblioteca "utime": usada para gerenciar o tempo

#"led" recebe a função "Pin" que está dentro da biblioteca "machine"
# Parâmetros: "15": porta do raspberry / "machine.Pin.OUT" indica que o pino é de saída
led = machine.Pin(15,machine.Pin.OUT)

while True: # define um loop

    led.value(1) #acende o led

    utime.sleep(2) #espera um segundo

    led.value(0) #apaga o led

    utime.sleep(2) #apaga led 