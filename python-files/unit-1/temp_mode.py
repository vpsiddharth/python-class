temp = 45.0
if temp > 40:
    print("Cooling on")
print("Check complete")

temp = float(input("Enclosure temperature: "))
if temp < 40:
    mode = "heater on"
elif temp <= 60:
    mode = "cooling"
else:
    mode = "shut down"
print("Operating mode:", mode)

marks = 95
if marks >= 90:
    grade = "DISTINCTION"
elif marks >= 40:
    grade = "PASS"
else:
    grade = "FAIL"
print(grade)
