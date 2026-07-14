import os
import sys
import time
import datetime
import RPi.GPIO as GPIO
from time import sleep


# using relay pin 17 for the pump
pin_num = 18

#### pump function ####
def pump_water( pump_time=4.5  ):
    now = datetime.datetime.now()
    now = now.strftime("%Y%m%d - %H:%M")
    print(f"pump on: {now}")    
    GPIO.setmode(GPIO.BCM)
    GPIO.setup( pin_num  , GPIO.LOW)
    time.sleep( pump_time )
    GPIO.setup( pin_num  , GPIO.HIGH)
    print("pump off")
    time.sleep( 50 )



if __name__ == "__main__":
    while True:
        log_file_name = "pump_log_file.txt"
        
        with open( log_file_name , "a" ) as f:
            now = datetime.datetime.now()
            now = now.strftime("%Y%m%d - %H:%M")
            f.write( f"{now}\n" ) 

        sleep_time = 40 # 12h break


        h_min = datetime.datetime.now()
        h_min = h_min.strftime("%H:%M")
        print(h_min)
        if h_min == "09:15":
            pump_water( 20 )

        time.sleep( sleep_time )

