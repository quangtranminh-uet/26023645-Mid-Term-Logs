a, b, c = map(int, input().split())
if not(a>0 and b>0 and c>0 and a+b>c and b+c>a and a+c>b):
    print("Khong phai tam giac")
elif a==b and b==c:
    print("Tam giac deu")
elif a==b or b==c or a==c:
    print("Tam giac can")
else:
    print("Tam giac thuong")