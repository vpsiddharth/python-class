battery = 100
minutes = 0
while battery > 20:
    battery -= 7
    minutes += 1
    print(f"minute {minutes:2d} -> battery {battery}%")
print(f"Low battery alert after {minutes} minutes ({battery}%)")
print("Alert")

while True:
    value = float(input("Enter battery % (0 - 100): "))
    if 0 <= value <= 100:
        break
    print("Out of range, try again")
print("accepted:", value)

value = 10
while value >= 1:
    print(value)
    value -= 1
print("Lift off")

total = 0
for n in range(1, 101):
    total += n
print("Sum of 1 to 100:", total)
