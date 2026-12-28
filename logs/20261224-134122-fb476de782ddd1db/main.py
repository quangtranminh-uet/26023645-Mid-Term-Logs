x0, y0 = map(float, input().split())
R = float(input())
x1, y1 = map(float, input().split())
d = (x1 - x0) ** 2 + (y1 - y0) ** 2
r2 = R ** 2
if d == r2:
  tt = "nam tren duong tron"
elif d < r2:
  tt = "nam trong duong tron"
else:
  tt = "nam ngoai duong tron"
print(f"A({x1:.2f}", {y1:.2f}) {tt})