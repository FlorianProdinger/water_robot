#import busio
#import digitalio
#import board
#import adafruit_mcp3xxx.mcp3008 as MCP
#import signal
#import sys
import time

### LED / pump
import RPi.GPIO as GPIO

# set GPIO mode
GPIO.setwarnings(False)

# using relay pin 18
pin_num = 18

def pump_water( pump_time=1.5  ):
     print("pump on")
     GPIO.setmode(GPIO.BCM)
     GPIO.setup( pin_num  , GPIO.OUT)
     time.sleep( pump_time )
     GPIO.setup( pin_num  , GPIO.IN)
     print("pump off")

while True:
    try:
     
     pump_water( pump_time=3.5  )
     #GPIO.setmode(GPIO.BCM)
     #GPIO.output( pin_num , 1 ) # GPIO.HIGH)
     #GPIO.output( pin_num , 0 ) #GPIO.LOW)
     print("on")
     time.sleep(2)
     
     #GPIO.setup( pin_num  , GPIO.IN)

     #GPIO.cleanup()
     print("off")
     time.sleep(2)

     break

    except KeyboardInterrupt:
     #GPIO.output( pin_num , 0 ) #GPIO.LOW)
     GPIO.cleanup()
     break



# data_list = []


# 
# window = 5000
# 
# while True:
#     try:
#      val_ = 0
#      for x in range( window ):
#       val_ = val_ + chan.value
#       out = val_/window
#      data_list.append( out )
#      
#      if  out > 9500 :
#         GPIO.output(18, 1 ) # GPIO.HIGH)
#         time.sleep(5)
#         GPIO.output(18, 0 ) #GPIO.LOW)
# 
#         print("led")
#      else:
#         GPIO.output(18,GPIO.LOW)
#      print(out)
#      time.sleep(1)
#     
#     except KeyboardInterrupt:
#         GPIO.cleanup()
#         break
# 


