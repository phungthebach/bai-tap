n = int(input())
a = []
for i in range(n):
	a.append(list(map(int,input().split())))
for i in range(n):
	print(a[i][i], end = " ")
print()
x = n - 1
for i in range(n):
	print(a[i][x], end = " ")
	x -= 1