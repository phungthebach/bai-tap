n , m = map(int,input().split())
a = []
for i in range(n):
	a.append(list(map(int,input().split())))
for i in range(n):
	for j in range(m):
		print(f"{a[i][j]:4}", end = "")
	print()