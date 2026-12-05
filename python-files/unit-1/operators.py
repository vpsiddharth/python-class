heading = 359
turn = 5
print("Wrong:", heading + turn)
print("Right:", (heading + turn) % 360)
print("Negative:", (-30) % 360)

distance = 8.0
limit = 10
print(distance < limit)
print(distance == limit)
print(0 <= distance < limit)

battery = 45
print(distance > 5 and battery > 20)
print(distance > 5 or battery > 90)
print(distance > 5)

distance = 35
battery = 50
docked = True
safe_to_move = distance > 10 and battery > 20 and not docked
print("Safe to move:", safe_to_move)
