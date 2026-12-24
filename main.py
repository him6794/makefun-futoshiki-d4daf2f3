import os
d=os.environ.get('MAKEFUN_INPUT_DIR','/input');o=os.environ.get('MAKEFUN_OUTPUT_DIR','/output')
f=sorted(x for x in os.listdir(d)if os.path.isfile(d+'/'+x))[0]
L=open(d+'/'+f).read().split();n=int(L[0]);p=1
G=list(map(int,L[p:p+n*n]));p+=n*n;p+=1
nb={}
for _ in range(int(L[p-1])):
    a,b,s,c,e=L[p:p+5];p+=5
    x=(int(a)-1)*n+int(b)-1;y=(int(c)-1)*n+int(e)-1
    nb.setdefault(x,[]).append((y,s=='<'));nb.setdefault(y,[]).append((x,s=='>'))
F=(1<<(n+1))-2
def D(G,i):
    r,c=divmod(i,n);u=0
    for k in range(n):
        u|=1<<G[r*n+k]|1<<G[k*n+c]
    z=F&~u
    for j,lt in nb.get(i,()):
        v=G[j]
        if v:z&=((1<<v)-1)if lt else F&~((1<<(v+1))-1)
    return z
def P(G):
    G=G[:]
    while 1:
        ch=0
        for i in range(n*n):
            if not G[i]:
                z=D(G,i)
                if not z:return
                if z&(z-1)==0:G[i]=(z&-z).bit_length()-1;ch=1
        if not ch:return G
def S(G):
    if G:=P(G):
        i,b=-1,n+1
        for x in range(n*n):
            if not G[x]and(k:=bin(D(G,x)).count('1'))<b:b,i=k,x
        if i<0:return G
        for v in range(1,n+1):
            if D(G,i)>>v&1:
                H=G[:];H[i]=v
                if R:=S(H):return R
R=S(G);os.makedirs(o,exist_ok=True)
open(o+'/'+(f[:-3]+'.out' if f.endswith('.in') else f+'.out'),'w').write('\n'.join(' '.join(map(str,R[r*n:(r+1)*n]))for r in range(n))+'\n')
