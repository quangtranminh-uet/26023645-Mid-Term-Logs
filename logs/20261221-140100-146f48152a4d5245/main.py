n, k = map(int, input(). split())
x = int(input(2))
y = int(input(k))
if 1 <= k and k <= n and n <= 10 ** 18 and k != 2 and 2 * x + k * y == n:
  print("Yes")
else:
  print("No")