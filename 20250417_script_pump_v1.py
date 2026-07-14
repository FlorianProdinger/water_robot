import os
import sys
import time
import datetime

## sensor and pump 
import busio
import digitalio
import board
import adafruit_mcp3xxx.mcp3008 as MCP
import signal
from adafruit_mcp3xxx.analog_in import AnalogIn
import RPi.GPIO as GPIO


from time import sleep


### LED / pump

# Create the SPI bus
spi = busio.SPI(clock=board.SCK, MISO=board.MISO, MOSI=board.MOSI)
# Create the cs (chip select)
cs = digitalio.DigitalInOut(board.D8)
# Create the MCP3008 object
mcp = MCP.MCP3008(spi, cs)
# Create an analog input channel on Pin 0
chan = AnalogIn(mcp, MCP.P0)
# set GPIO mode
GPIO.setwarnings(False)


# using relay pin 17 for the pump
pin_num = 18

#### pump function ####
def pump_water( pump_time=4.5  ):
     print("pump on")
     GPIO.setmode(GPIO.BCM)
     GPIO.setup( pin_num  , GPIO.OUT)
     time.sleep( pump_time )
     GPIO.setup( pin_num  , GPIO.IN)
     print("pump off")


pump_water()


