print("Hello, Robotics!")

robot_name = "VAJRA"
battery = 91
temprature = 32.5

print("Robot:", robot_name)
print("Battery:", battery, "%")
print("Temperature:", temprature, "°C")

if battery < 20:
    print("warning:low battery")
else:
    print("battery level is sufficient")


