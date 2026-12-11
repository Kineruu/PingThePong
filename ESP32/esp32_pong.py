# Writing pingpong onto esp32
from machine import Pin
import time

L_UP = Pin(5)
#L_DOWN = Pin(5)

#R_UP = Pin(6)
#R_DOWN = Pin(7)

while True:
    time.sleep(.5)
    #print(L_UP.value(), L_DOWN.value(), R_UP.value(), R_DOWN.value())
    print(L_UP.value())

