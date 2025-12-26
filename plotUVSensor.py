#!/usr/bin/env python3

import RPi.GPIO as GPIO
import ADC0834
import time
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import pandas as pd

sns.set()
sns.set_style("darkgrid", {'grid.linestyle': '--'})
sns.set_context("paper", 1.5, {"lines.linewidth": 2})
sns.set_palette("winter_r", 8, 1)

# Setup plot
plt.ion()
fig, ax = plt.subplots()
x_data = []
y_data = []
line, = ax.plot(x_data, y_data)

plt.title('UV vs Time')
plt.xlabel('Time (Seconds)')
plt.ylabel('UV')

start_time = time.time()

## ADC0834 pins defined in ADC0834 library
## TODO - extend the class to accept any GPIO pin configuration by passing them as input
# LedPin = 22

def setup():
    # global led_val
    # Set the GPIO modes to BCM Numbering
    GPIO.setmode(GPIO.BCM)
    # Set all LedPin's mode to output and initial level to High(3.3v)
    # GPIO.setup(LedPin, GPIO.OUT, initial=GPIO.HIGH)
    ADC0834.setup()
    # Set led as pwm channel and frequece to 2KHz
    # led_val = GPIO.PWM(LedPin, 2000)
    # Set all begin with value 0
    # led_val.start(0)

def destroy():
    # Stop all pwm channel
    # led_val.stop()
    # Release resource
    GPIO.cleanup()
def loop():
    while True:
        analogVal = ADC0834.getResult()
        print ('analog value = %d' % analogVal)
        # led_val.ChangeDutyCycle(analogVal*100/255)
        
        ## Store data for plotting
        # 1. Get the current time and simulated voltage (replace this with real reading)
        t = time.time() - start_time
        voltage = analogVal  # Replace with your voltage reading logic
        # 2. Update data
        x_data.append(t)
        y_data.append(voltage)
        line.set_xdata(x_data)
        line.set_ydata(y_data)
        # 3. Rescale axes if needed
        ax.relim()
        ax.autoscale_view()
        # 4. Redraw plot
        plt.draw()
        plt.pause(0.05)  # Allows GUI to update, and gives time between readings
        time.sleep(0.2)
if __name__ == '__main__':
    setup()
    try:
        loop()
    except KeyboardInterrupt: # When 'Ctrl+C' is pressed, the program destroy() will be executed.
        destroy()
        
        readings_dict ={"Time":x_data, "UV":y_data}
        df = pd.DataFrame(readings_dict)
        print(df.describe())
        # Save summary statistics to a text file
        with open("uv_summary.txt", "w") as f:print(df.describe(), file=f)
        # Stop updating plot and leave as static figure
        plt.ioff()
        print("\nKeyboard interrupt detected. Saving figure and cleaning up...")
        # Save the current figure
        plt.savefig("uv_plot.png")  # or use a timestamped filename
        plt.close()
