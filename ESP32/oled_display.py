from machine import Pin, I2C
from ESP32.drivers.sh1106 import SH1106_I2C

i2c = I2C(
    0,
    scl=Pin(1),
    sda=Pin(2),
    freq=400000
)

oled = SH1106_I2C(128, 64, i2c)