from src.embbedFirmata import *
import time

ardu = ArduinoUno()

ardu.start()

ardu.pinMode(13, OUTPUT)
ardu.pinMode(0, ANALOG)

ardu.sample()

while True:
    ardu.digitalWrite(13, 1)

    time.sleep(1)

    ardu.digitalWrite(13, 0)

    time.sleep(1)

    print(ardu.analogRead(0))
