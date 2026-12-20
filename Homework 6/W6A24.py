import ast
def dau(a):
	k = []
	for i in a:
		if i != 0 :
			k.append(i)
		else:
			k.insert(i,0)
	return k
def cuoi(a):
    k = []
    dem = 0
    for i in a:
        if i == 0:
            dem += 1
        else:
            k.append(i)
    for i in range(dem):
        k.append(0)
    return k
a = ast.literal_eval(input())
print(dau(a))
print(cuoi(a))