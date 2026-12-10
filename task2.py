
def rejected(l,n,w):
    a=[]
    q=[]
    for id,i in enumerate(l):
        while q and q[0]<= i-w:
            q.pop(0)
        
        if len(q)>=n:
            a.append(id)
        else:
            q.append(i)
            
    return a

        


asd=rejected([10, 11, 12, 13, 14, 20],2,5)
print(asd) 



#part b
#rejected_per_client([("a",1), ("b",1), ("a",2), ("a",3), ("b",3), ("a",7)], N=2, W=5)-> [3]
def rejected_per_client(l,n,w):
    a=[]
    clients={}
    for id,i in enumerate(l):
        if i[0] not in clients:
            clients[i[0]]=[]
        
        while clients[i[0]] and clients[i[0]][0]<= i[1]-w:
            clients[i[0]].pop(0)
        if len(clients[i[0]])>=n:
            a.append(id)
        else:
            clients[i[0]].append(i[1])
                    
    return a
asdd=rejected_per_client([("a",1), ("b",1), ("a",2), ("a",3), ("b",3), ("a",7)], n=2, w=5)
print(asdd)







    
