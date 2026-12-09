def solution(rules):
    next={}
    incoming={}
    l=set()
    for rule in rules:
        a,b=rule[0],rule[2]
        if a in next and next[a]!=b:
            return 'IMPOSSIBLE'
        next[a]=b
        incoming[b]=1
        l.add(a)
        l.add(b)

    start=[i for i in l if i not in incoming]
    if len(start) != 1:
        return "IMPOSSIBLE"
    start=start[0]
    word=''
    current=start
    visited=set()
    while current:
        if current in visited:
            return 'IMPOSSIBLE'
        visited.add(current)
        word+=current
        current=next.get(current)
    
    
    if len(visited) != len(l):
        return "IMPOSSIBLE"
    return word
tests = [
    ["P>E", "E>R", "R>U"],
    ["I>N", "A>I", "P>A", "S>P"],
    ["U>N", "G>A", "R>Y", "H>U", "N>G", "A>R"],
    ["A>B", "B>A"],
    ["A>B", "A>C"],
    ["A>B", "C>D"],
    ["A>B", "A>B"],
    [],
    ["A>B", "B>C", "X>Y", "Y>X"],
    ["A>A"],
    ["P>E", "P>E", "E>R", "R>U"],
    ["A>B", "C>D", "E>F"]
]
for r in tests:
    print(solution(r))


