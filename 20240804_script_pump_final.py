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


## control the camera
from picamera import PiCamera
from time import sleep

cam = PiCamera()

camera_dir = "/home/pi/Documents/20240801_watering_robot/20240807_pictures/"

if not os.path.exists( camera_dir ):
    os.makedirs( camera_dir )
    print(f"created out dir:\n{camera_dir}")


def capture_func(   ):
 file_out_name =  f'{datetime.datetime.now().strftime("%y%m%d%H%M") }_pic.jpg'
 file_out_abs = os.path.join( camera_dir , file_out_name )
 cam.capture( file_out_abs )
 #cam.start_preview()
 #print( f"taking picture... {file_out_name} ")
 #sleep( sleep_time )
 #cam.stop_preview()

# initial picture
capture_func(  )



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


#### sensor
hour_current = int( datetime.datetime.now().strftime("%H%M") ) 

window = 25000
data_list = []
water_12h_check = False
hour_start = int( datetime.datetime.now().strftime("%H%M") ) + 100
while True:
    while hour_current == int( datetime.datetime.now().strftime("%H%M") ): 
     time.sleep( 10 )
    hour_current = int( datetime.datetime.now().strftime("%H%M") ) 
    try:
     
     # average senor data
     val_ = 0
     for x in range( window ):
      val_ = val_ + chan.value
      out = round( val_/ window , 0 )
     
     data_list.append( out )

     print( f"{hour_current},{out},{water_12h_check}" ) #, len(data_list) )
     

     if  out > 9000 and not water_12h_check :
         print("pumping water")
         capture_func()
         pump_water( 3.5 )
         capture_func(  )
         water_12h_check = True


     minute = int( datetime.datetime.now().strftime("%M") )
     if minute == 0 or len(data_list) == 50 :
         print("taking foto and saving data")
         capture_func(  )
         file_out_name_d = f'data_{datetime.datetime.now().strftime("%y%m%d")}.txt'
         file_out_abs = os.path.join( camera_dir , file_out_name_d )
         with open( file_out_abs , 'w') as file:
          for line in data_list:
           file.write(f"{line}\n")
     
     if  1200  == hour_current:
         print( "time check noon" )
         print( hour_current)
         water_12h_check = False

     if hour_start -600 == hour_current:
         print( "time check - 6" )
         print( hour_current)
         water_12h_check = False

     if 820 == hour_current and not water_12h_check:
         print( "time check with watering" )
         print( hour_current)
         pump_water( 3 )
         water_12h_check = True

     if hour_start -1200 == hour_current:
         print( "time check -12" )
         print( hour_current)
         water_12h_check = False
     if hour_start + 1200 == hour_current:
         print( "time check +12" )
         print( hour_current)
         water_12h_check = False


    except KeyboardInterrupt:
        break

