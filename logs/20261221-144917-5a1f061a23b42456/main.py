a, b = map(float, input(). split())
R = float(input())
c, d = map(float, input().split())
if (((c - a) ** 2 + (d - b) ** 2) ** 1/2) == R:
  print("A(c, d) nam tren duong tron")
elif (((c - a) ** 2 + (d - b) ** 2) ** 1/2) <= R:
  print("A(c, d) nam trong duong tron")
else:
  print("A(c, d) nam ngoai duong tron")
