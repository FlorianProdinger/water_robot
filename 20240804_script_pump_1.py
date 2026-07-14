
import time
import busio
import digitalio
import board
import adafruit_mcp3xxx.mcp3008 as MCP
import signal
import sys



### LED
import RPi.GPIO as GPIO
import time

# set GPIO mode
GPIO.setmode(GPIO.BCM)
GPIO.setwarnings(False)

# using relay pin 18
GPIO.setup(18,GPIO.OUT)


from adafruit_mcp3xxx.analog_in import AnalogIn

# Create the SPI bus
spi = busio.SPI(clock=board.SCK, MISO=board.MISO, MOSI=board.MOSI)

# Create the cs (chip select)
cs = digitalio.DigitalInOut(board.D8)

# Create the MCP3008 object
mcp = MCP.MCP3008(spi, cs)

# Create an analog input channel on Pin 0
chan = AnalogIn(mcp, MCP.P0)


def signal_handler(sig, frame):
    sys.exit(0)

# Set the signal handler for SIGINT (Ctrl+C)
signal.signal(signal.SIGINT, signal_handler)

data_list = []

window = 2500

while True:
    try:
     val_ = 0
     for x in range( window ):
      val_ = val_ + chan.value
      out = val_/window
     data_list.append( out )
     
     if  out > 9500 :
        GPIO.output(18,GPIO.HIGH)
        time.sleep(2.5)
        GPIO.output(18,GPIO.LOW)

        print("led")
     else:
        GPIO.output(18,GPIO.LOW)
     print(out)
     time.sleep(1)
    
    except KeyboardInterrupt:
        GPIO.cleanup()
        break



