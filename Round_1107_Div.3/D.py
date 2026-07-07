t = int(input())
result = []
for i in range(t):
    n = int(input())
    a = [int(x) for x in input().split()]
    b = [int(x) for x in input().split()]
    diff = [y-x for x,y in zip(a,b)]
 
    summ = 0
    no_printed = False
    for j in range(n):
        summ+=diff[j]
        if summ<0:
            print('NO')
            no_printed = True
            break
    if not no_printed:
        print('YES')