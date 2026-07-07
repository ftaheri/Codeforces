t = int(input())
for i in range(t):
    l_s = int(input())
    s = input()
    clusters = 1
    for j in range(1,l_s):
        if s[j]!=s[j-1]:
            clusters+=1
    
    if clusters ==2:
        print(2)
    else:
        print(1)