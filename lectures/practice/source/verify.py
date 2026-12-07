"""Independent arithmetic/trace checks and artifact completeness audit.

This is a content audit, not part of any student's exam. Run after build.py.
"""
from collections import deque
from itertools import combinations
from math import inf
from pathlib import Path
import heapq
import json
import re
from pypdf import PdfReader
from bank import EXAMS

OUT=Path(__file__).resolve().parents[1]
CHECKS=[]
def check(name, actual, expected):
    assert actual==expected, (name, actual, expected)
    CHECKS.append(name)

# Arrays, queues, and move-to-front.
a=[8,3,6,1,9]; a.insert(2,7); removed=a.pop(4)
check('00 array trace',(removed,a),(1,[8,3,7,6,9]))
q=deque(); counts=[]
for t in [1,100,3001,3002,6002]:
    q.append(t)
    while q and q[0]<t-3000:q.popleft()
    counts.append(len(q))
check('02 inclusive recent calls',counts,[1,2,3,3,2])
check('02 expression',18-4*3+8/2,10)
s=[1,2,3,4,5]; ranks=[]
for x in [4,2,4,4,1]:
    i=s.index(x);ranks.append(i);s.pop(i);s.insert(0,x)
check('03 move-to-front',(ranks,s),([3,2,1,0,2],[1,4,2,3,5]))
def copies(mode):
    cap=2; total=0; events=[]
    for n in range(9):
        if n==cap:
            total+=cap;cap=cap*2 if mode=='double' else cap+2;events.append((n+1,cap))
    return events,total
check('03 doubling',copies('double'),([(3,4),(5,8),(9,16)],14))
check('03 fixed increment',copies('add'),([(3,4),(5,6),(7,8),(9,10)],20))

# Trees and heaps.
tree={'A':('B','C'),'B':('D','E'),'C':('F','G'),'F':(None,'H')}
def traversal(v,mode):
    if v is None:return []
    l,r=tree.get(v,(None,None));L=traversal(l,mode);R=traversal(r,mode)
    return [v]+L+R if mode=='pre' else L+[v]+R if mode=='in' else L+R+[v]
check('04 preorder',traversal('A','pre'),list('ABDECFHG'))
check('04 inorder',traversal('A','in'),list('DBEAFHCG'))
check('04 postorder',traversal('A','post'),list('DEBHFGCA'))
heap=[3,7,5,12,9,8]; heapq.heappush(heap,2)
check('05 insert',heap,[2,7,3,12,9,8,5]);heapq.heappop(heap)
check('05 remove',heap,[3,7,5,12,9,8])
heap=[9,4,7,1,3,6,2];heapq.heapify(heap)
check('05 bottom-up result',heap,[1,3,2,4,9,6,7])

# AVL insertion/deletion independently computed with ordinary null children.
class Node:
    def __init__(self,k,l=None,r=None):self.k=k;self.l=l;self.r=r
def height(t):return -1 if t is None else 1+max(height(t.l),height(t.r))
def left(t):
    y=t.r;t.r=y.l;y.l=t;return y
def right(t):
    y=t.l;t.l=y.r;y.r=t;return y
def balance(t):
    if t is None:return None
    if height(t.l)-height(t.r)>1:
        if height(t.l.r)>height(t.l.l):t.l=left(t.l)
        return right(t)
    if height(t.r)-height(t.l)>1:
        if height(t.r.l)>height(t.r.r):t.r=right(t.r)
        return left(t)
    return t
def insert(t,k):
    if t is None:return Node(k)
    if k<t.k:t.l=insert(t.l,k)
    else:t.r=insert(t.r,k)
    return balance(t)
def delete(t,k):
    if k<t.k:t.l=delete(t.l,k)
    elif k>t.k:t.r=delete(t.r,k)
    elif not t.l:return t.r
    elif not t.r:return t.l
    else:
        s=t.r
        while s.l:s=s.l
        t.k=s.k;t.r=delete(t.r,s.k)
    return balance(t)
def structure(t):return None if t is None else (t.k,structure(t.l),structure(t.r))
def leaf(k):return (k,None,None)
t=None
for k in [50,30,70,20,40,35]:t=insert(t,k)
check('07 LR insertion',structure(t),(40,(30,leaf(20),leaf(35)),(50,None,leaf(70))))
t=Node(40,Node(20,Node(10,Node(5)),Node(30)),Node(60,Node(50)))
check('07 deletion',structure(delete(t,50)),(20,(10,leaf(5),None),(40,leaf(30),leaf(60))))
t=Node(30,Node(20,Node(10),Node(25)),Node(40))
check('07 deletion tie',structure(delete(t,40)),(20,leaf(10),(30,leaf(25),None)))
t=None
for k in [30,10,20,40,50]:t=insert(t,k)
check('wrap AVL',structure(t),(20,leaf(10),(40,leaf(30),leaf(50))))
sizes={-1:0,0:1}
for h in range(1,6):sizes[h]=1+sizes[h-1]+sizes[h-2]
check('07 AVL minimum sizes',[sizes[h] for h in range(1,6)],[2,4,7,12,20])

# Graph traversals, distances, and MSTs.
def graph(vertices,edges):
    g={v:[] for v in vertices}
    for u,v in edges:g[u].append(v);g[v].append(u)
    return {v:sorted(ns) for v,ns in g.items()}
g=graph('ABCDEFG',['AB','AC','BD','BE','CE','DF','EF'])
seen=set();discovered=[];finished=[];dfs_edges=[]
def dfs(u):
    seen.add(u);discovered.append(u)
    for v in g[u]:
        if v not in seen:dfs_edges.append(u+v);dfs(v)
    finished.append(u)
dfs('A')
check('10 DFS orders',(discovered,finished),(list('ABDFEC'),list('CEFDBA')))
check('10 DFS edges',dfs_edges,['AB','BD','DF','FE','EC'])
queue=deque(['A']);parents={'A':None};order=[]
while queue:
    u=queue.popleft();order.append(u)
    for v in g[u]:
        if v not in parents:parents[v]=u;queue.append(v)
check('10 BFS order',order,list('ABCDEF'))
check('10 BFS parents',parents,{'A':None,'B':'A','C':'A','D':'B','E':'B','F':'D'})
edges=[('S','A',4),('S','B',1),('B','A',2),('B','C',5),('A','C',1),('A','D',7),('C','D',3),('C','E',6),('D','E',1)]
verts=list('SABCDE');dist={v:inf for v in verts};dist['S']=0;pending=set(verts);parent={};rows=[]
while pending:
    u=min(pending,key=lambda v:(dist[v],v));pending.remove(u)
    for a,b,w in edges:
        if a==u and b in pending and dist[a]+w<dist[b]:dist[b]=dist[a]+w;parent[b]=a
    rows.append((u,[dist[v] for v in verts]))
check('11 all Dijkstra rows',rows,[('S',[0,4,1,inf,inf,inf]),('B',[0,3,1,6,inf,inf]),('A',[0,3,1,4,10,inf]),('C',[0,3,1,4,7,10]),('D',[0,3,1,4,7,8]),('E',[0,3,1,4,7,8])])
check('11 parents',parent,{'A':'B','B':'S','C':'A','D':'C','E':'D'})
wedges=[('A','B',4),('A','C',2),('B','C',1),('B','D',5),('C','D',8),('C','E',10),('D','E',2),('D','F',6),('E','F',3)]
verts=list('ABCDEF');keys={v:inf for v in verts};keys['A']=0;parents={};pending=set(verts);prim=[]
while pending:
    u=min(pending,key=lambda v:(keys[v],v));pending.remove(u);prim.append((u,parents.get(u),keys[u]))
    for a,b,w in wedges:
        v=b if a==u else a if b==u else None
        if v in pending and w<keys[v]:keys[v]=w;parents[v]=u
check('12 Prim selections',prim,[('A',None,0),('C','A',2),('B','C',1),('D','B',5),('E','D',2),('F','E',3)])
def is_tree(sub):
    if len(sub)!=len(verts)-1:return False
    adj=graph(verts,[(a,b) for a,b,w in sub]);vis=set();todo=[verts[0]]
    while todo:
        u=todo.pop()
        if u in vis:continue
        vis.add(u);todo.extend(adj[u])
    return len(vis)==len(verts)
trees=[(sum(w for a,b,w in sub),sub) for sub in combinations(wedges,5) if is_tree(sub)]
best=min(w for w,sub in trees)
check('12 exhaustive MST weight',best,13)
check('12 CE excluded from every MST',all(('C','E',10) not in sub for w,sub in trees if w==best),True)

# Hashing and sorting.
check('13 polynomial codes',[97*31+98,98*31+97],[3105,3135])
check('13 compression',[3105%11,3135%11],[3,0])
table=[None]*7;traces=[]
for k in [10,17,24,5,12]:
    probes=[];i=k%7
    while table[i] is not None:probes.append(i);i=(i+1)%7
    probes.append(i);table[i]=k;traces.append(probes)
check('13 linear probes',traces,[[3],[3,4],[3,4,5],[5,6],[5,6,0]])
check('13 linear table',table,[12,None,None,10,17,24,5])
check('13 quadratic',[(2+i*i)%11 for i in range(6)],[2,3,6,0,7,5])
check('13 double hashing',[(2+i*4)%11 for i in range(6)],[2,6,10,3,7,0])
a=[8,3,6,2,5];steps=[];counts=[]
for i in range(1,len(a)):
    temp=a[i];j=i-1;count=0
    while j>=0 and temp<a[j]:a[j+1]=a[j];j-=1;count+=1
    a[j+1]=temp;steps.append(a.copy());counts.append(count)
check('14 insertion states',steps,[[3,8,6,2,5],[3,6,8,2,5],[2,3,6,8,5],[2,3,5,6,8]])
check('14 shifts',counts,[1,1,3,2])
a=[7,2,5,1,4];steps=[];swaps=0
for i in range(len(a)-1):
    j=min(range(i,len(a)),key=lambda j:a[j])
    if j!=i:swaps+=1
    a[i],a[j]=a[j],a[i];steps.append(a.copy())
check('14 selection states',steps,[[1,2,5,7,4],[1,2,5,7,4],[1,2,4,7,5],[1,2,4,5,7]])
check('14 selection swaps',swaps,3)
a=[8,3,7,1,6,2,5];l=0;r=len(a)-2;pivot=a[-1]
while l<=r:
    while l<=r and a[l]<pivot:l+=1
    while l<=r and a[r]>=pivot:r-=1
    if l<r:a[l],a[r]=a[r],a[l];l+=1;r-=1
a[l],a[-1]=a[-1],a[l]
check('15 in-place partition',(a,l),([2,3,1,5,6,8,7],3))
a=[329,457,657,839,436,720,355];stages=[]
for divisor in [1,10,100]:a=sorted(a,key=lambda x:x//divisor%10);stages.append(a)
check('15 radix passes',stages,[[720,355,436,457,657,329,839],[720,329,436,839,355,457,657],[329,355,436,457,657,720,839]])

# Validate coverage, marks, LaTeX, and compiled question numbering.
check('deck count',len(EXAMS),16)
check('total question count',sum(len(e['questions']) for e in EXAMS),130)
check('all decks covered',sorted(e['source'] for e in EXAMS),sorted(p.name for p in (OUT.parent/'slides').glob('*.pdf')))
for e in EXAMS:
    target=100 if e['slug'].startswith('wrap') else 50
    check(e['slug']+' marks',sum(q['marks'] for q in e['questions']),target)
    for i,q in enumerate(e['questions'],1):
        marks=re.findall(r'^\([a-z]\) \[(\d+)\]',q['prompt'],re.M)
        if marks:check(f'{e["slug"]} Q{i} subpart marks',sum(map(int,marks)),q['marks'])
    for folder,suffix in [('exams','exam'),('answers','answers')]:
        stem=OUT/folder/(e['slug']+'-'+suffix)
        source=stem.with_suffix('.tex').read_text(encoding='utf-8')
        assert '\t' not in source and 'ZZTOKEN' not in source
        reader=PdfReader(stem.with_suffix('.pdf'))
        text='\n'.join(p.extract_text() for p in reader.pages)
        for i in range(1,len(e['questions'])+1):
            assert len(re.findall(r'\bQ'+str(i)+r'\.',text))==1,(stem,i)
        assert 'extbf' not in text and 'ZZTOKEN' not in text
        assert all(len(p.extract_text().strip())>100 for p in reader.pages)
        CHECKS.append(stem.name+' completeness')
check('combined exam pages',len(PdfReader(OUT/'all-practice-exams.pdf').pages),65)
check('combined answer pages',len(PdfReader(OUT/'all-answer-keys.pdf').pages),
      sum(len(PdfReader(p).pages) for p in (OUT/'answers').glob('*.pdf')))
report={'passed':len(CHECKS),'checks':CHECKS}
(OUT/'source'/'verification-report.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
print(f'{len(CHECKS)} content and artifact checks passed.')
