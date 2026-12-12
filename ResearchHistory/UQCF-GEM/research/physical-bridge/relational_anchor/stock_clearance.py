def vertices(nodes,i):return [i]+[v for c in nodes[i] for v in vertices(nodes,c)]
def clear_role(state,nodes,child,x,y,path):
    proper=vertices(nodes,child)[1:]
    if x==y or not state[x]&(1<<child) or not state[y]&(1<<child):raise ValueError('clearance root boundary')
    if any(state[y]&(1<<v) for v in proper):raise ValueError('destination used in proper descendants')
    used=[v for v in proper if state[x]&(1<<v)]
    for v in used:state[y]|=1<<v;path.append(state[:])
    for v in reversed(used):state[x]&=~(1<<v);path.append(state[:])
