import json as j,os
from math import log
from statistics import median as m
def c(t,v):
 n=len(t);y=[log(x)for x in v];s=sorted(y);p=s[-n//10];b,k=max((s[i]-s[i-1],i)for i in range(1,n*3//4))
 u=s[k-1];r=sum((x<=u)^(y<=u)for x,y in zip(y,y[1:]));q=b>=.35 and u<p-1.05 and(r>1 or(r==1 and b>1.5 and u<p-1.9))
 A=[X for X,Z in zip(t,y)if Z>u]if q else t;B=[Z for Z in y if Z>u]if q else y;N=len(A)
 if N<15 or A[-1]-A[0]<14:return'insufficient_data',None
 G=m(B[:25]);d=[z-G for z in B];w=[m(d[i:i+8])for i in range(N-7)];P=max(w)
 if P<.15:return'no_change',None
 f=next((i for i in range(len(w))if min(w[i:i+6])>=.15),next(i for i in range(len(w))if w[i]>=.15))
 e=next((A[i]for i in range(f,N)if d[i]>=.8*w[-1]),A[-1]);h='spike'if w[-1]<.5*P else'step'if(e-A[f])/(A[-1]-A[f])<.25 else'rise'
 W=.3 if h=='rise' else.15
 J=next((i for i in range(f,N)if d[i]>=W),f)
 while J>0 and d[J-1]>W:J-=1
 o=(A[J-1]+A[J])/2 if J>0 else A[0]
 if N-J<7 or A[-1]-A[J]<14:return'insufficient_data',None
 return('spike_recovery'if h=='spike' else'step_stable'if h=='step' else'sustained_rise'),o
D=os.getenv('MAKEFUN_INPUT_DIR','/input');O=os.getenv('MAKEFUN_OUTPUT_DIR','/output');F=os.listdir(D)[0];z=j.load(open(D+'/'+F));L,o=c(z['timestamps'],z['values']);j.dump({'label':L,'onset_time':o},open(O+'/'+F[:-3]+'.out','w'))
