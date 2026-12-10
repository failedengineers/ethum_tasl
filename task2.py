#rejected([1, 1, 1, 2, 3, 4, 5, 6], N=3, W=3) -> [3, 4]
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




    
