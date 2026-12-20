n = int(input())
a = list(map(int,input().split()))
for i in range(10):
	if i not in a:
		print(i , end = " ")