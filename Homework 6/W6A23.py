import ast
def xoa(a , x):
	k = []
	for i in a:
		if i >= x :
			k.append(i)
	return k
a = ast.literal_eval(input())
x = int(input())
print(xoa(a , x))

