def add(x):
    if x <= 0:
        return 0
    else:
        return x + add(x-1)
        
# 1,2,3,4,5
# 1,3,6,10,15
print(add(int(5)))
