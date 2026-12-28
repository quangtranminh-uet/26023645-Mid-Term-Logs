a, b = map(int, input(). split())
def tong_uoc(n):
    tong = 0
    for i in range(1, n // 2 + 1):
        if n % i == 0:
            tong += i
    return tong
if tong_uoc(a) == b and tong_uoc(b) == a:
    print("true")
else:
    print("false")