a, b = map(float, input(). split())
R = float(input())
c, d = map(float, input().split())
if (((c - a) ** 2 + (d - b) ** 2) ** 1/2) == R:
  print("A(3, 4) nam tren duong tron")
elif (((c - a) ** 2 + (d - b) ** 2) ** 1/2) <= R:
  print("A(3, 4) nam trong duong tron")
else:
  print("A(3, 4) nam ngoai duong tron")
