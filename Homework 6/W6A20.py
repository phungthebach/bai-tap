import ast
def check(a , k):
	for i in range(len(a)):
		if a[i] == k:
			return i + 1
	return -1
a = ast.literal_eval(input())
k = int(input())
print(check(a , k))