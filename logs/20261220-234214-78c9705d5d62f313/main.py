N = eval(input())
T = eval(input())
sn = [31, 29, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
if T < 1 or T > 12 or N < 1 or N > sn[T-1]:
    print("invalid")
else:
  tong = 0
  for i in range(T - 1):
      tong += sn[i]
  tong += n
  print(tong)