robot_name = "Alpha"
battery_pct = 78.5
is_docked = True
waypoints = 12
print(robot_name, battery_pct, is_docked, waypoints)
print(type(robot_name), type(battery_pct), type(is_docked), type(waypoints))

battery = 100
print("start:", battery)
battery = battery - 15
print("after:", battery)
battery -= 15
print("later:", battery)

battery = 45
if battery < 50:
    print("BATTERY IS LOW")
    print("Charging recommended")
    print("Docking now...")
print("Status check done")
