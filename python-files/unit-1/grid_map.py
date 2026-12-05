waypoints = [(0, 0), (2, 3), (5, 1)]
for wp in waypoints:
    print("Heading to", wp)

for i in range(3):
    print("scan", i)

for i in range(1, 6):
    print(i, end=" ")
print()
for i in range(10, 0, -2):
    print(i, end=" ")
print()

readings = [22.5, 23.1, 21.8, 24.0, 22.9]
total = 0
for r in readings:
    total += r
print(f"sum: {total:.2f}")
print("count:", len(readings))
print(f"mean: {total / len(readings):.2f}")

obstacles = [(1, 2), (3, 3), (0, 4)]
for row in range(5):
    line = ""
    for col in range(5):
        line += "#" if (row, col) in obstacles else "."
    print(line)

obstacles = [(2, 3), (1, 7), (5, 5)]
for i in range(8):
    cells = []
    for j in range(8):
        if (i, j) in obstacles:
            cells.append("X")
        elif (i, j) == (0, 0):
            cells.append("S")
        elif (i, j) == (7, 7):
            cells.append("G")
        else:
            cells.append(".")
    print(" ".join(cells))

readings = [12, -1, 34, 78, 15]
for r in readings:
    if r < 0:
        continue
    if r > 70:
        print("Danger at", r)
        break
    print("reading safe:", r)
