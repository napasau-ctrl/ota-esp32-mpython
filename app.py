from machine import Pin

led = Pin("LED",Pin.OUT)

def run():
  print("HelloWorld V.3")
  led.on()
