import time
from AADFramework.ArduinoComponents import ServoMotor, DigitalInput, DigitalOutput, ControlBoard, InputMonitor
from AADFramework.ArduinoComponents import menuGenerator

controller = ControlBoard('COM3')
redLED=controller.buildDigitalOutput(6,'redLED')
greenLED=controller.buildDigitalOutput(7,'greenLED')
irSensor = controller.buildDigitalInput(4, 'irSensor')
xMotor = controller.buildServoMotor(8, 'xMotor')
xMotor.homePos = 0
xMotor.minAngle = 0
xMotor.maxAngle = 90
yMotor = controller.buildServoMotor(9, 'yMotor')
yMotor.homePos = 0
yMotor.minAngle = 0
yMotor.maxAngle = 90
button = controller.buildDigitalInput(5, 'button')
monitor = controller.buildInputMonitor()
controller.start()
monitor.start()
while True:
    if irSensor.getCountValue() >= 1:
        greenLED.turnOn() #to indiacte that there is no problem while running
        yMotor.turnTo(45, 1)
        yMotor.turnTo(0, 5)
        time.sleep(2)
        xMotor.turnTo(90, 1) #this code to use to indicate where to turn the motor
        yMotor.turnTo(45, 1)
        time.sleep(2)
        yMotor.turnTo(0, 5)
        xMotor.turnTo(0,5)
        print('item placed.')
    elif button.getCountValue() >= 1:
        greenLED.turnOff()
        redLED.turnOn() #to indicate if there is a error while running the arm
        xMotor.emergencyStop() #this is used to stop both the motors
        yMotor.emergencyStop()
        print('machine stopped.')
        break
controller.shutdown()

