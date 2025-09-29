from microbit import *

# robot
# init
pins.analog_write_pin(AnalogPin.P8, 0)
pins.analog_set_period(AnalogPin.P8, 5000)
# pins.digital_write_pin(DigitalPin.P12, 0) 
pins.analog_write_pin(AnalogPin.P12, 0)


# loop
while True:
    pins.analog_write_pin(AnalogPin.P8, 200)
    basic.pause(2000)
    pins.analog_write_pin(AnalogPin.P8, 800)
    basic.pause(1000)


