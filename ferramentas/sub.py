import sys
def sub(f,prs):
    p=f if '/' in f else f'capitulos/{f}.typ'; s=open(p).read()
    for a,b in prs:
        if s.count(a)<1: print('NÃO ACHEI',f,a[:70]); continue
        s=s.replace(a,b)
    open(p,'w').write(s)
