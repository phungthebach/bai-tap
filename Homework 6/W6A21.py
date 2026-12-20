a = list(input().split())
d={}
for i in range(len(a)):
	d[a[i]] = d.get(a[i] , ()) + (i ,)
print(d)