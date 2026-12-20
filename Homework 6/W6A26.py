import ast
a = ast.literal_eval(input())
s = 0
for i in range(1 , len(a)-1):
	if a[i-1] < a[i] > a[i+1]:
		s += a[i]
print(s)