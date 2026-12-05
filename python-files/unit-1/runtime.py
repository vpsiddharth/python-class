battery = int(input("Enter battery pct: "))
print(battery + 10)

name = "Alpha"
level = 78.456
print("Robot", name, "at", level, "%")
print(f"Robot {name} at {level}%")
print(f"Robot {name} at {level:.1f}%")
print(f"{name: <10} | {level: >3.2f}|")

capacity = float(input("Enter battery capacity (mAh): "))
current = float(input("Enter current drawn by the robot (mA): "))
print(f"Estimated runtime: {capacity / current:.2f} hours")
