
import time
import busio
import digitalio
import board
import adafruit_mcp3xxx.mcp3008 as MCP
import signal
import sys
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

window = 2500

while True:
    try:
     val_ = 0
     for x in range( window ):
      val_ = val_ + chan.value
      out = val_/window
     print(val_)
     time.sleep(1)
    
    except Exception as e:
        break



