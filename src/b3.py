import json,subprocess as sp,numpy as np,soundfile as sf,sys
D=dict(box=13.4,pisa=14,event=13.8,trio=13.6,letter=14)
V=dict(box=[[0,1.961,.03],[2.178,3.3,2.1],[3.664,5.079,3.35],[5.405,6.535,4.9],[6.854,8.023,6.15],[9.917,11.994,7.7],[8.33,9.556,10.42]],
pisa=[[0,1.161,.03],[1.476,3.71,1.4],[4.147,6.656,3.72],[6.967,8.062,6.28],[9.903,13.28,7.5],[8.378,9.534,11.12]],
event=[[0,1.659,.03],[2.448,4.049,1.8],[4.528,6.994,3.55],[7.392,8.779,6.15],[10.768,13.595,7.7],[9.107,10.366,11.1]],
trio=[[0,1.712,.03],[2.577,4.707,1.8],[5.28,7.509,3.98],[12.932,15.578,6.3],[8.007,9.934,9.08],[10.267,12.391,11.05]],
letter=[[0,1.763,.03],[5.079,6.767,1.85],[7.47,8.968,3.55],[9.52,10.594,5.06],[11.047,12.363,6.16],[12.756,13.619,7.52],[16.659,18.941,8.45],[14.149,16.178,11.0]])
M=dict(box=([[0,.17],[2.05,2.6],[3.3,5],[4.85,6.7],[6.1,8.4],[8.0,8.4],[10.4,10.3]],7.4,10.4),
pisa=([[0,.9],[1.35,2.4],[3.7,5],[6.2,7.4],[8.9,7.4],[11.1,10.2]],7.4,11.1),
event=([[0,.3],[1.75,2.2],[3.5,5.4],[6.1,7.2],[7.6,7.2],[9.1,7.2],[10.7,9.0]],7.6,10.7),
trio=([[0,.8],[1.75,2.6],[4.0,4.9],[6.2,4.9],[7.6,5.2],[9.1,7.1],[11,9.2]],6.2,11),
letter=([[0,0],[1.8,2.8],[3.5,4.5],[5.05,5.7],[6.15,7.1],[7.5,8.5],[8.5,7.1],[9.8,8.5],[11,10],[12,11]],8.5,12))
rg=np.random.default_rng(3);out={}
for n in D:
    g=.32 if n=='letter' else .42;o=[];sh=0
    for i,(a,b,t) in enumerate(V[n]):
        u=t+sh
        if o:u=max(u,o[-1][2]+o[-1][1]-o[-1][0]+g)
        sh=u-t;o.append([a,b,round(u,2)])
    N=round(D[n]+sh,1);xs=[0]+[p[2] for p in o]+[N];ys=[0]+[p[2] for p in V[n]]+[D[n]]
    xs[1]=ys[1]=.03;out[n]=o;W=[[round(x,3),y] for x,y in zip(xs,ys)]
    h=open(n+'2.html').read();i=h.rindex('</script>')
    h=h[:i].replace('const D='+str(D[n]),'const D='+str(N),1)+f"\nconst WW={json.dumps(W)},zz0=window.seek;window.seek=t=>{{let i=1;while(i<WW.length-1&&t>WW[i][0])i++;const[a,b]=WW[i-1],[c,d]=WW[i];zz0(b+(t-a)*(d-b)/(c-a))}};"+h[i:]
    h=h.replace('<body>','<style>body{transform-origin:0 0;transform:translate(20px,189px) scale(.91)}</style><body>',1)
    assert 'const D='+str(N) in h and 'scale(.91)' in h,n
    open(n+'3.html','w').write(h)
    inv=lambda t:float(np.interp(t,ys,xs));mp,sa,pa=M[n]
    x,sr=sf.read(n+'.wav');x=x if x.ndim==1 else x.mean(1);w=np.zeros(int(N*sr));f=int(.03*sr)
    mp=[[inv(a),b] for a,b in mp]
    for i,(a,b) in enumerate(mp):
        e=mp[i+1][0] if i+1<len(mp) else N;k=int((e-a)*sr)+f;s=x[int(b*sr):int(b*sr)+k].copy()
        if i:s[:f]*=np.linspace(0,1,f)
        if i+1<len(mp):s[-f:]*=np.linspace(1,0,f)
        j=int(a*sr);s=s[:len(w)-j];w[j:j+len(s)]+=s
    r=np.sqrt((w**2).mean());t=np.arange(int(.45*sr))/sr;z=rg.standard_normal(len(t))*np.hanning(len(t))*r*1.6;j=int(inv(sa)*sr);w[j:j+len(z)]+=z
    t=np.arange(int(.6*sr))/sr;z=np.sin(2*np.pi*(55*t+18*(1-np.exp(-t*18))))*np.exp(-t*7)*r*5;j=int(inv(pa)*sr);z=z[:len(w)-j];w[j:j+len(z)]+=z
    t=int(.35*sr);w[-t:]*=np.linspace(1,0,t);w*=.8/abs(w).max();sf.write(n+'3.wav',w,sr);print(n,N,'phones',round(N-inv(sa),1),'payoff',round(N-inv(pa),1));print(json.dumps(o))
