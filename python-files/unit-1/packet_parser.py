raw = "Alpha Rover"
print(f"[{raw}]")
print(f"[{raw.strip()}]")
print(raw.strip().lower())
print(raw.strip().upper())
print(raw.strip().replace(" ", "_"))
print("Rover" in raw)

packet = "T:25;H:60;B:78"
for field in packet.split(";"):
    key, value = field.split(":")
    print(key, "->", float(value))

custom = "gps:12.5,45.2,80;motor_current:0.5,0.7"
for field in custom.split(";"):
    key, value = field.split(":")
    numbers = [float(v) for v in value.split(",")]
    print(key, "->", numbers)
