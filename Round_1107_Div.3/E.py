#time limit issue
t = int(input())
for i in range(t):
    n = int(input())
    values = [int(x) for x in input().split()]
    edges = {}
    for j in range(n-1):
        x,y = [int(x) for x in input().split()]
        if x not in edges:
            edges[x] = {y}
        else:
            edges[x].add(y)
 
        if y not in edges:
            edges[y] = {x}
        else:
            edges[y].add(x)
    
    summ = 0
    for j in range(len(values)):
        v = values[j]
 
        if int(pow(v,0.5)) == (pow(v,0.5)) :
            if len(edges[j+1]) <2:
                continue
            else:
                cluster_sizes = []
                for e in edges[j+1]:
                    connected = {e}
                    visited = {j+1}
                    cluster_sizes.append(0)
                    while len(connected)>0:
                        e = connected.pop()
                        if e in visited:
                            continue
                            
                        cluster_sizes[-1] += 1
                        connected = connected.union(edges[e]-{e})
                        visited.add(e)
 
                # with the point inside
                for c1 in range(len(cluster_sizes)):
                    for c2 in range(c1+1,len(cluster_sizes)):
                        summ+= cluster_sizes[c1]*cluster_sizes[c2]
                        for c3 in range(c2+1,len(cluster_sizes)):
                            summ+= cluster_sizes[c1]*cluster_sizes[c2] * cluster_sizes[c3]
                
    print(summ)