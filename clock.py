import matplotlib.pyplot as plt
import numpy as np
import time
from datetime import datetime

r = 5  

while True:
    plt.clf()  


    now = datetime.now()
    sec = now.second
    minute = now.minute
    hour = now.hour % 12

   
    sec_angle = (2 * np.pi / 60) * sec
    min_angle = (2 * np.pi / 60) * minute
    hour_angle = (2 * np.pi / 12) * hour

    
    sec_x = r * np.cos(sec_angle - np.pi/2)
    sec_y = r * np.sin(sec_angle - np.pi/2)

    min_x = (r-1) * np.cos(min_angle - np.pi/2)
    min_y = (r-1) * np.sin(min_angle - np.pi/2)

    hour_x = (r-2) * np.cos(hour_angle - np.pi/2)
    hour_y = (r-2) * np.sin(hour_angle - np.pi/2)

    # draw clock circle
    circle = plt.Circle((0, 0), r, fill=False)
    plt.gca().add_patch(circle)

    # draw hands
    plt.plot([0, sec_x], [0, sec_y])     # seconds
    plt.plot([0, min_x], [0, min_y], linewidth=2)  # minutes
    plt.plot([0, hour_x], [0, hour_y], linewidth=3)  # hours

    # formatting
    plt.xlim(-6, 6)
    plt.ylim(-6, 6)
    plt.gca().set_aspect('equal')
    plt.title("Analog Clock")

    plt.pause(0.001)  # update display
    time.sleep(1)