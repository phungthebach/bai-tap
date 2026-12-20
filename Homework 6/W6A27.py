a = list(map(int,input().split()))
x = int(input())
check = 0
for i in range(len(a)):
	if a[i] < x:
		print(i + 1 , end = " ")
		check = 1
if check == 0:
	print(-1)