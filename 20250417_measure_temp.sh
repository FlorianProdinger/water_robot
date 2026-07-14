#!/bin/bash

while true; do
  date +"%Y-%m-%d %H:%M:%S - $(vcgencmd measure_temp)" >> temperature_log.txt
  sleep 300 # Sleep for 300 seconds (5 minutes)
done


