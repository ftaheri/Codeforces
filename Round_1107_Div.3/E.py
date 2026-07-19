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

#final solution
from collections import deque
t = int(input())

out = []
for _ in range(t):
    n = int(input())
    
    values = [int(x) for x in input().split()] 
    
    edges = [[] for _ in range(n)]
    degree = [0] * n
    
    # Read edges
    for _ in range(n - 1):
        x,y = [int(x) for x in input().split()] 
        x-=1
        y-=1

        edges[x].append(y)
        edges[y].append(x)
        degree[x] += 1
        degree[y] += 1
        
    sizes = [[] for _ in range(n)]
    
    leaves = deque()
    for j in range(n):
        if degree[j] == 1:
            leaves.append(j)
            
    processed_edges = 0
    
    # degree tracking 
    while leaves and processed_edges + 1 < n:
        j = leaves.popleft()
        
        previous_cluster_size = sum(sizes[j])
        sizes[j].append(n - 1 - previous_cluster_size)
        
        # Find the active neighbor
        for neighbor in edges[j]:
            if degree[neighbor] > 0:
                vertex = neighbor
                break
        
        sizes[vertex].append(previous_cluster_size + 1)
        
        # Decrease degree instead of popping from the array
        degree[j] -= 1
        degree[vertex] -= 1
        processed_edges += 1
        
        if degree[vertex] == 1:
            leaves.append(vertex)
    
    summ = 0
    for j in range(n):
        v = values[j]
        r = int(v**0.5)
        if r * r == v:
            if len(sizes[j]) < 2:
                continue
                
            summ1 = 0
            summ2 = 0
            summ3 = 0
            for s in sizes[j]:
                summ1 += s
                summ2 += s * s
                summ3 += s * s * s
                
            two_pointers = (summ1 ** 2 - summ2) // 2
            three_pointers = (summ1 ** 3 + 2 * summ3 - 3 * summ2 * summ1) // 6
            summ += two_pointers + three_pointers
            
    print(summ)
