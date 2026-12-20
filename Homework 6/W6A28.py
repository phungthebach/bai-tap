a = list(map(int,input().split()))
check1 = 0
check2 = 0
for i in range(1 , len(a)):
	if a[i] >= a[i-1]:
		check1 = 1
	if a[i] <= a[i-1]:
		check2 = 1
if check1 == 0:
	print("Giam")
elif check2 == 0:
	print("Tang")
else:
	print("Vo danh")