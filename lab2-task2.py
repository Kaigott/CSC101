def distance(x1, y1, x2, y2):
    xdist = (x2-x1)**2
    ydist = (y2-y1)**2

    bothdist = (xdist+ydist)**0.5

    return bothdist

point1x = int(input("Add first x point: "))
point1y = int(input("Add first y point: "))

point2x = int(input("Add second x point: "))
point2y = int(input("Add second y point: "))

print("Distance between", point1x, point1y, "and", point2x, point2y, "is", distance(point1x, point1y, point2x, point2y))
