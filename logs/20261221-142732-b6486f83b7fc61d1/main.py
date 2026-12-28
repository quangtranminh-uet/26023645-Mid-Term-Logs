a, b = map(float, input(x0, y0).split())
R = float(input())
c, d = map(float, input(x1, y1).split())
if (((c - a) ** 2 + (d - b) ** 2) ** 1/2) == R:
  print("A(x1, y1) nam tren duong tron")
elif (((c - a) ** 2 + (d - b) ** 2) ** 1/2) <= R:
  print("A(x1, y1) nam trong duong tron")
else:
  print("A(x1, y1) nam ngoai duong tron")