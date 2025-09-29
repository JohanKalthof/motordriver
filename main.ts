//  robot
//  init
pins.analogWritePin(AnalogPin.P8, 0)
pins.analogSetPeriod(AnalogPin.P8, 5000)
//  pins.digital_write_pin(DigitalPin.P12, 0) 
pins.analogWritePin(AnalogPin.P12, 0)
//  loop
while (true) {
    pins.analogWritePin(AnalogPin.P8, 200)
    basic.pause(2000)
    pins.analogWritePin(AnalogPin.P8, 800)
    basic.pause(1000)
}
