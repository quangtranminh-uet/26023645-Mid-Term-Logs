n, k = map(int, input(). split())
x = 2
y = k
if 1 <= k and k <= n and n <= 10 ** 18 and k != 2 and 2 * x + k * y == n:
  print("YES")
else 1 <= k and k <= n and n <= 10 ** 18 and k != 2 and 2 * x + k * y != n:
  print("NO")