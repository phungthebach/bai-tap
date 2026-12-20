import ast
def vtln(a):
	indx = 1
	mx = a[0]
	for i in range(len(a)):
		if a[i] > mx :
			indx = i + 1
			mx = a[i]
	return indx
a = ast.literal_eval(input())
print(vtln(a))