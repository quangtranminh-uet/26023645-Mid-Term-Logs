a, b = map(float, input(). split())
R = float(input())
c, d = map(float, input().split())
if (((c - a) ** 2 + (d - b) ** 2) ** 1/2) == R:
  print("A(5.00, 5.00) nam ngoai duong tron")
elif (((c - a) ** 2 + (d - b) ** 2) ** 1/2) <= R:
  print("A(3.00, 4.00) nam trong duong tron")
else:
  print("A(3.00, 4.00) nam tren duong tron")
