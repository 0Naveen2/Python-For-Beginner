a=[[1,2,3],
   [2,3,4],
   [3,4,5]]
b=[[6,5,4],
   [5,4,3],
   [4,3,2]]

sum=[[0,0,0],
     [0,0,0],
     [0,0,0]]

for i in range(len(a)):
    for j in range(len(a[0])):
        sum[i][j]= a[i][j]+b[i][j]

for i in sum:
    print(i)