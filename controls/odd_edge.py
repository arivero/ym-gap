#!/usr/bin/env python3
"""Finite contractions for odd-edge.md. No sampling or fitted transfer rates."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import product, combinations_with_replacement
import sympy as sp

Z=sp.zeros(2)
I=sp.eye(2)
pauli=[sp.Matrix([[0,1],[1,0]]),sp.Matrix([[0,-sp.I],[sp.I,0]]),sp.diag(1,-1)]
gamma=[sp.Matrix.vstack(sp.Matrix.hstack(Z,I),sp.Matrix.hstack(I,Z))]+[
    sp.Matrix.vstack(sp.Matrix.hstack(Z,-sp.I*s),sp.Matrix.hstack(sp.I*s,Z))
    for s in pauli]
def spin(dirs):
    out=sp.eye(4)
    for d in dirs:
        out=sp.expand(out*(sp.eye(4)-(1 if d>0 else -1)*gamma[abs(d)-1]))
    return int(sp.trace(out))

def edges(path):
    return list(zip(path,path[1:]+path[:1]))

def integral(paths):
    """Haar integral of a product of traces with exactly two uses of each link."""
    links=defaultdict(list)
    for r,path in enumerate(paths):
        for i,(a,b) in enumerate(edges(path)):
            legs=((r,i),(r,(i+1)%len(path)))
            links[tuple(sorted((a,b)))].append((a<b,legs if a<b else legs[::-1]))
    neighbors=defaultdict(list)
    for pair in links.values():
        assert len(pair)==2
        (s,a),(t,b)=pair
        if s==t:
            return Q(0)
        for u,v in zip(a,b):
            neighbors[u].append(v)
            neighbors[v].append(u)
    components=0
    while neighbors:
        stack=[next(iter(neighbors))]
        components+=1
        while stack:
            stack.extend(neighbors.pop(stack.pop(),[]))
    return Q(3)**(components-len(links))


def mixed():
    # Two oriented squares, numbered cyclically. Temporal links join j to j+4.
    bottom=list(range(4))
    top=list(range(4,8))
    def direction(a,b):
        if a//4 != b//4:
            assert a%4==b%4
            return 1 if b>a else -1
        return [2,3,-2,-3][a%4] if (b-a)%4==1 else -direction(b,a)
    total=Q(0)
    count=0
    for start in range(4):
        r=[(start+i)%4 for i in range(4)]
        u=[a+4 for a in r]
        temporal=[r[0],r[1],u[1],u[0]]
        loop=[r[0],r[3],r[2],r[1],u[1],u[2],u[3],u[0]]
        for a,b,c,d in product([1,-1],repeat=4):
            path=loop[::d]
            h=integral([bottom[::a],top[::b],temporal[::c],path])
            if not h:
                continue
            count+=1
            tr=spin([direction(i,j) for i,j in edges(path)])
            assert tr==-32 and a*b==-1 and h==Q(1,9)
            total+=(-tr)*Q(-a*b,36)*Q(1,6)*h
    assert count==8 and total==Q(32,243)
    print('Mixed coefficient from oriented traces and color identifications:',total)


def pair():
    for g in gamma:
        for sign in (-1,1):
            t=sp.eye(4)+sign*g
            assert t*t==2*t and t*(sp.eye(4)-sign*g)==sp.zeros(4)
    for n in (1,2,3):
        value=Q(0)
        r=[2,3,-2,-3]
        for j in range(4):
            base=r[j:]+r[:j]
            for a,b in product([1,-1],repeat=2):
                def traverse(s):
                    return base if s==1 else [-x for x in base[::-1]]
                t=spin(traverse(a)+[1]*n+traverse(b)+[-1]*n)
                assert t==16*4**n*a*b
                value+=Q(t*a*b,108)
        assert value==Q(64,27)*4**n
    print('Pair corner spin traces, projector contraction and source factors pass')


def gauge():
    # Matrix entry covariance for Re, Im from Haar U_ij conjugate(U_kl).
    var=Q(1,2*3)
    frame=[1,1,0]
    eigen=[Q(1,3)*var**3*frame[a]*frame[b]
           for a,b,j in product(range(3),range(3),range(2))]
    assert Counter(eigen)=={Q(1,648):8,Q(0):10}
    residue=4*sum(var*(Q(1,3)*var**3*e)**2 for e in frame)
    assert residue==Q(4,3*648**2)
    # First pure seam through excess 2. Allow all endpoint trialities
    # and frame orientations on the square, with at most one spatial term.
    for m in range(3,6):
        for d in range(6-m):
            for factors in combinations_with_replacement(range(8),m):
                used=[e for e in factors if e<4]
                if len(set(used))<4-d:
                    continue
                for signs in product([-1,1],repeat=m):
                    deg=Counter()
                    for i,o in zip(factors,signs):
                        deg[i%4]+=o
                        if i<4:
                            deg[(i+1)%4]-=o
                    if all(a%3==0 for a in deg.values()):
                        assert len(used)==m and len(set(used))==4
    y=Q(145,1000)
    assert Q(27,32)+9*y**4/(1-y)**2<Q(85,100)
    assert 27*Q(20,1600)+9*Q(2,5)**4/(1-Q(2,5))**2<1
    print('Gauge rank, Haar contraction, frame overlap, boundary trialities and rows pass')


if __name__ == '__main__':
    gauge()
    pair()
    mixed()
