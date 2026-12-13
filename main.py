from glob import*
n,=glob('/input/*');t=open(n).read().split();i=1;z=open('/output/'+n[7:-2]+'out','w')
while i<len(t):
 r=int(t[i]);i+=2;g='#'.join(t[i:i+r]);w=len(t[i])+1;i+=r;s,e=map(g.find,'SE');v={s:0};f=[s]
 for p in f:f+=[q for q in(p-1,p+1,p-w,p+w)if 0<=q<len(g)and g[q]>'#'and q not in v and v.setdefault(q,v[p]+1)]
 print(v.get(e,-1),file=z)