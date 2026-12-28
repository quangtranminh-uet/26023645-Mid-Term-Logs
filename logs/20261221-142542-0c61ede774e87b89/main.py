x0, y0 = map(float, input().split())
R = float(input())
x1, y1 = map(float, input().split())
if (((x1 - x0) ** 2 + (y1 -y0) ** 2) ** 1/2) == R:
  print("A(x1, y1) nam tren duong tron")
elif: (((x1 - x0) ** 2 + (y1 -y0) ** 2) ** 1/2) <= R
  print("A(x1, y1) nam trong duong tron")
else:
  print("A(x1, y1) nam ngoai duong tron")