d = eval(input())
k = int(input())
moi = {}
for a, gia_tri in d.items():
    if gia_tri > k:
        moi[a] = gia_tri
print(moi)