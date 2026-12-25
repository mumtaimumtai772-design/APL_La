Score =[ [99, 60, 75, 48],[50, 45, 90, 39],[55,77,66, 25]]

Fail = [x for row in Score for x in row if x < 50]

print(Fail)

