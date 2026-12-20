n , m , k = map(int,input().split())
a = []
k-=1
for i in range(n):
	a.append(list(map(int,input().split())))
col = 0
row = 0
if k < m:
	for i in range(n):
		col += a[i][k]
if k < n:
	for i in range(m):
		row += a[k][i]
print(col , row)