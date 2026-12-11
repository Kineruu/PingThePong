from lcd_display import display
from oled_display import oled

display.clear(0x0000)

oled.fill(0)
oled.text("PONG", 0, 0)
oled.text("ESP32", 0, 16)
oled.rotate(True)

oled.show()