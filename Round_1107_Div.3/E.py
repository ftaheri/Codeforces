#time limit exceeded on test 3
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

#time limit exceeded on test 5
t = int(input())
for i in range(t):
    n = int(input())
    values = [int(x) for x in input().split()]
    edges = [[] for _ in range(n)]

    for j in range(n-1):
        x,y = [int(x) for x in input().split()]
        edges[x-1].append(y-1)
        edges[y-1].append(x-1)

    sizes = [[] for _ in range(n)]
    processed_edges = 0
    while(len(edges) > processed_edges+1):
        for j in range(len(edges)):
            #find leaf
            if len(edges[j]) == 1:
                previous_cluster_size = sum(sizes[j])
                sizes[j].append(n-1-previous_cluster_size)
                vertex = edges[j][0]
                sizes[vertex].append(previous_cluster_size+1)
                for k in range(len(edges[vertex])):
                    if edges[vertex][k] == j:
                        edges[vertex][k], edges[vertex][-1] = edges[vertex][-1], edges[vertex][k]
                        edges[vertex].pop() #remove with O(1)
                        break
                
                edges[j].pop()
                processed_edges += 1
        
    summ = 0
    for j in range(len(values)):
        v = values[j]
        if int(pow(v,0.5)) == (pow(v,0.5)) :
            for c1 in range(len(sizes[j])):
                for c2 in range(c1+1,len(sizes[j])):
                    summ+= sizes[j][c1]*sizes[j][c2]
                    for c3 in range(c2+1,len(sizes[j])):
                        summ+= sizes[j][c1]*sizes[j][c2] * sizes[j][c3]

    print(summ)
