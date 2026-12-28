n, k = map(int, input(). split())
x, y = map(int, input(). split())
if 1 <= k and k <= n and n <= 10 ** 18 and k != 2 and 2 * x + k * y == n:
  print("YES")
else: 
  print("NO")