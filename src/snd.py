import numpy as np,wave,sys,subprocess
sr=44100;rg=np.random.default_rng(4)
class S:
    def __init__(s,D):s.D=D;s.a=np.zeros(int((D+3)*sr))
    def add(s,t,x,g=1):
        i=max(0,int(t*sr));x=x[:len(s.a)-i];s.a[i:i+len(x)]+=g*x
    def n(s,t,m,d,g=.2,k='sin',dec=5):
        f=440*2**((m-69)/12);T=np.arange(int(d*sr))/sr;p=f*T
        w={'sin':np.sin(2*np.pi*p),'sq':np.sign(np.sin(2*np.pi*p))*.5,'pl':np.sin(2*np.pi*p)+.4*np.sin(4*np.pi*p)*np.exp(-T*9)+.25*np.sin(2*np.pi*p*4.02)*np.exp(-T*14),'tri':2*abs(2*(p%1)-1)-1,'pad':sum(np.sin(2*np.pi*p*c) for c in(1,1.004,.997,2.001))/4}[k]
        e=np.exp(-T*dec)if k!='pad' else np.minimum(1,T/.4)*np.minimum(1,(d-T)/.5)
        e=e*np.minimum(1,T/.004)*np.minimum(1,(d-T)/.01);s.add(t,w*e,g)
    def noise(s,t,d,g,lo=.05,shape='hump'):
        n=int(d*sr);x=rg.standard_normal(n);k=max(1,int(1/lo));x=np.convolve(x,np.ones(k)/k,'same');x/=abs(x).max()+1e-9
        T=np.linspace(0,1,n);s.add(t,x*(np.sin(np.pi*T)**1.5 if shape=='hump' else np.exp(-T*7)),g)
    def kick(s,t,g=.6):
        T=np.arange(int(.3*sr))/sr;s.add(t,np.sin(2*np.pi*(48*T+9*(1-np.exp(-T*30))))*np.exp(-T*11),g)
    def hat(s,t,g=.08):s.add(t,np.diff(rg.standard_normal(2600))*np.exp(-np.arange(2599)/600),g)
def termo():
    s=S(17.2)
    s.noise(0,5,.35,.02);s.noise(3.5,5.5,.5,.03)
    for i,(t,m) in enumerate([(0,57),(2.1,53),(4.1,50),(6.1,45)]):s.n(t,m,2.4,.35,'pad');s.n(t,m+7,2.4,.2,'pad');s.n(t,m+24,1.2,.3,'pl',3);s.kick(t,.7)
    for i in range(9):s.hat(6.3+i*.13,.05)
    s.noise(8.2,.5,.3,.3);T=np.arange(int(1.6*sr))/sr;s.add(8.9,np.sin(2*np.pi*(150*T+170*T**2))*T/1.6,.25)
    b=.46;ch=[(60,64,67),(65,69,72),(67,71,74),(60,64,67)]
    for k in range(14):
        t=10.5+k*b
        if t>16.6:break
        s.kick(t,.6);s.hat(t+b/2,.1);c=ch[(k//2)%4]
        for j,m in enumerate(c):s.n(t+(b/2 if k%2 else 0),m,.4,.13,'pl',6)
        s.n(t,c[0]-24,.4,.4,'tri',4);s.n(t+b/2,c[k%3]+12,.3,.16,'pl',7)
    return s
def chat():
    s=S(18.6)
    for t,l in[(0.02,1),(1.5,0),(2.7,1),(3.9,0),(5.5,1),(7.4,0),(9.6,1),(10.7,1)]:
        s.n(t,76 if l else 84,.12,.5,'sin',22);s.n(t+.07,83 if l else 79,.16,.4,'sin',18)
        if l and t>1:
            for q in range(5):s.add(t-.7+q*.12,rg.standard_normal(500)*np.exp(-np.arange(500)/90),.07)
    b=60/84;ch=[(57,60,64,67),(53,57,60,64),(55,59,62,65),(52,55,59,62)]
    for k in range(25):
        t=k*b;c=ch[(k//4)%4]
        if k%4==0:
            for m in c:s.n(t,m,2.6,.08,'pad')
        if k%2==0:s.kick(t,.32)
        else:s.noise(t,.15,.1,.4,'d')
        s.hat(t+b/2,.03);s.n(t+b/2,c[(k*3)%4]+12,.5,.07,'pl',5)
    s.noise(12.95,.6,.3,.2);s.n(13.4,72,1.2,.25,'pl',3);s.n(13.4,79,1.2,.2,'pl',3)
    return s
def weather():
    s=S(17.4);b=60/126
    for i,m in enumerate([67,67,74,72,70,72]):s.n(i*b*.75,m,.5,.28,'pad' if 0 else 'pl',4);s.n(i*b*.75,m-12,.5,.2,'tri',4)
    for k in range(int(17/b)):
        t=k*b
        if 6<t<8.4:continue
        s.hat(t,.06);s.hat(t+b/2,.03);r=[43,43,46,41][(k//4)%4]if t<8.4 else[48,43,45,41][(k//4)%4]
        s.n(t,r,.25,.3,'tri',7);s.n(t+b/2,r+12,.15,.15,'sq',14)
        if k%4==0:s.kick(t,.5)
        if t>8.4 and k%2==0:
            for m in(0,4,7):s.n(t,r+24+m,.35,.1,'pl',5)
    for i in range(4):s.noise(2.5+i*.75,.25,.25,.3);s.n(2.7+i*.75,64-i*3,.3,.3,'pl',6);s.n(8.95+i*.5,72+[0,4,7,12][i],.5,.35,'pl',4)
    s.noise(6,.4,.4,.3)
    for i in range(8):s.n(6.15+i*.26,81 if i%2 else 76,.24,.22,'sq',3)
    s.noise(11.6,.5,.3,.2);return s
def game():
    s=S(17.6);b=.15
    mel=[57,0,60,0,64,0,63,60,57,0,56,0,57,0,52,0]
    for k in range(int(9.2/b)):
        m=mel[k%16]
        if m:s.n(k*b,m+12,.13,.12,'sq',6)
        if k%2==0:s.n(k*b,[33,33,29,32][(k//16)%4]+12,.14,.3,'tri',3)
        if k%4==2:s.add(k*b,rg.standard_normal(1500)*np.exp(-np.arange(1500)/250),.06)
    for t in(3.2,5.8,6.3,8.6,9.1):s.n(t,88,.07,.25,'sq',4)
    for t in(4.6,7.4):
        for i in range(6):s.n(t+i*.05,60-i*4,.06,.22,'sq',2)
    for i in range(24):s.n(9.55+i*.06,50+i*1.5,.07,.2,'sq',2)
    s.noise(9.6,1.6,.25,.4)
    for i,m in enumerate([72,72,72,76,79,76,79,84]):s.n(11.2+i*.14,m,.2,.22,'sq',4);s.n(11.2+i*.14,m-12,.2,.2,'tri',4)
    win=[72,76,79,84,83,79,76,79,74,77,81,86,84,81,77,74]
    for k in range(int(5/b)):
        t=12.6+k*b;s.n(t,win[k%16],.13,.12,'sq',6)
        if k%2==0:s.n(t,[48,50][(k//8)%2]-(0 if k%4 else 12)+12,.14,.28,'tri',3)
        if k%4==2:s.add(t,rg.standard_normal(1500)*np.exp(-np.arange(1500)/250),.06)
    return s
def letter():
    s=S(19.4);b=.36
    A=[(76,1),(79,.5),(81,.5),(79,1),(76,1),(74,1),(76,.5),(74,.5),(72,2),(69,1),(72,.5),(74,.5),(76,1),(72,1),(74,3),(76,1),(79,.5),(81,.5),(84,1),(81,1),(79,1),(76,1),(74,.5),(76,.5),(72,3)]
    t=0;i=0
    while t<18.6:
        m,l=A[i%len(A)];i+=1
        if not 9.9<t<11.3:s.n(t,m+12,1.4,.2,'pl',3.2);s.n(t+.004,m+24,.8,.06,'sin',6)
        t+=l*b
    for k in range(int(18.6/(b*4))):
        t=k*b*4;r=[60,57,53,55][k%4]
        if 9.9<t<11.3:continue
        for j,m in enumerate((0,4 if r!=57 else 3,7)):s.n(t+j*b,r+m,1.2,.11,'pl',3)
    for a,d in[(0,.4),(1.3,1.1),(2.8,1.1),(4.5,.8),(5.7,.7),(7.1,.8),(8.5,.7),(10,.8),(11.8,.7)]:
        for q in range(int(d/.09)):s.noise(a+q*.09,.075,.1,.6)
    s.kick(11,1);s.noise(11,.25,.4,.3,'d')
    for k in range(int(6/.18)):
        if 13.4+k*.18<19:s.add(13.4+k*.18,np.diff(rg.standard_normal(3000))*np.exp(-np.arange(2999)/500),.05 if k%2 else .09)
    return s
def supra():
    s=S(18);s.noise(0,4,.3,.02);s.noise(3.4,4.6,.3,.025);b=.21
    m=[69,72,76,74,72,71,69,71,72,71,69,68,69,76,74,72,74,76,77,76,74,72,71,69]
    k=0;t=0
    while t<17.6:
        fast=t>9.4;st=b*(1 if fast else 1.7)
        if not 7.4<t<8.3:
            j=0 if fast else rg.uniform(-.02,.02);s.n(t+j,m[k%24]-(0 if fast else 12),.5,.3 if fast else .22,'pl',6)
            if fast:s.n(t+.012,m[k%24]+12,.3,.08,'pl',9)
            if k%6==0:s.n(t,[45,40,45,38][(k//6)%4],.8,.45,'tri',3);fast and s.kick(t,.55)
            if fast and k%6==3:s.kick(t,.35);s.n(t,57,.4,.15,'pl',6)
            if fast and k%3==2:s.add(t,rg.standard_normal(2600)*np.exp(-np.arange(2600)/420),.13)
        k+=1;t+=st
    for q in range(5):s.n(2.62+q*.03,96+q*3,.5,.12,'pl',7)
    s.noise(7.55,.5,.3,.3);T=np.arange(int(1.1*sr))/sr;s.add(8.2,np.sin(2*np.pi*(180*T+240*T**2))*T,.25);s.noise(9.5,.7,.3,.5,'d');return s
def event():
    s=S(17.8);b=60/128
    for k in range(int(17.4/b)):
        t=k*b;on=t<2.15 or t>8.9;mid=2.15<t<5.3
        if on:
            s.kick(t,.9);s.hat(t+b/2,.13);k%2 and s.noise(t,.18,.22,.6,'d')
            for q in(.25,.5,.75):s.n(t+q*b,[33,33,36,31][(k//4)%4]+12,.12,.35,'sq',9)
            for q,m in enumerate((69,72,76,81)):s.n(t+q*b/4,m+[0,0,3,-2][(k//4)%4],.12,.13,'sq',14)
        elif mid and k%2==0:s.kick(t,.5*(5.3-t)/3)
    s.noise(2.2,3.6,.4,.02)
    for i in range(12):s.n(2.4+i*.24,76-i*2,.2,.16,'sin',9)
    s.n(5.4,33,1.6,.6,'pad');s.kick(5.4,.9)
    for i in range(3):s.kick(7.4+i*.47,1);s.n(7.4+i*.47,57+i*5,.6,.35,'pl',4)
    T=np.arange(int(1.4*sr))/sr;x=rg.standard_normal(len(T))*(T/1.4)**2;s.add(7.5,x,.13);return s
def trio():
    s=S(16.6);b=60/116
    for k in range(int(16.3/b)):
        t=k*b;w=sum(t>x for x in(3.1,5.3,7.5))
        s.hat(t+b/2,.08)
        s.n(t,[40,40,43,45][k%4],.22,.35,'tri',6);s.n(t+b*.5,[52,40,55,47][k%4],.14,.22,'tri',8)
        if w>0 or t<2.5:s.kick(t,.55)
        if w>1 and k%2:s.noise(t,.16,.2,.5,'d')
        if w>2:
            for m in(64,67,71,74):s.n(t+b/2,m,.16,.08,'sq',12)
        if w>1:s.n(t+b*.75,[76,79,81,83,81,79,76,74][k%8],.2,.15,'pl',7)
    for a in(2.7,4.9,7.1):s.noise(a,.45,.4,.3);s.n(a+.45,79,.6,.35,'pl',5);s.n(a+.45,86,.6,.25,'pl',5);s.kick(a+.45,1)
    s.noise(11.05,.4,.4,.3);s.kick(11.3,1);return s
def dark():
    s=S(18.4)
    for i in range(60):
        t=rg.uniform(0,7.2);s.n(t,rg.choice([98,100,101]),.06,.05,'sin',20);s.n(t+.07,rg.choice([98,100]),.05,.04,'sin',20)
    s.noise(0,7,.1,.02)
    for t,m in((.1,45),(1.7,57),(3.2,52),(4.9,62)):s.n(t,m,.5,.35,'pl',5);s.n(t+.12,m+4,.5,.25,'pl',5)
    s.n(5.3,38,1.0,.4,'tri',2)
    t=6.3
    while t<12.9:
        r=.055 if t>7 else mix(.16,.055,(t-6.3)/.7);s.add(t,np.sin(2*np.pi*62*np.arange(1800)/sr)*np.exp(-np.arange(1800)/500)+rg.standard_normal(1800)*np.exp(-np.arange(1800)/250)*.25,.3 if t<7.6 else .1);t+=r
    s.noise(7.4,.5,.4,.4,'d')
    for j,m in enumerate((60,64,67,72,76)):s.n(7.45+j*.06,m,1.6,.25,'pl',2.5)
    b=.2;m=[72,76,79,76,81,79,77,79,77,74,76,72,74,77,81,79,77,74,76,79,76,72,71,74]
    for k in range(int(9.2/b)):
        t=8.6+k*b;s.n(t,m[k%24],.4,.27,'pl',6)
        if k%6==0:s.n(t,[48,53,43,48][(k//6)%4],.8,.45,'tri',3);s.kick(t,.6)
        if k%6==3:s.kick(t,.35);s.n(t,60,.3,.12,'pl',6)
        if k%3==2:s.add(t,rg.standard_normal(2600)*np.exp(-np.arange(2600)/420),.12)
    return s
def mix(a,b,k):return a+(b-a)*k
def silent():
    s=S(19);b=60/196;k=0
    for i in range(int(19*14)):
        s.add(i/14,rg.standard_normal(300)*np.exp(-np.arange(300)/60),.035)
    s.noise(0,19,.03,.6)
    A=[76,0,79,76,0,72,74,76, 77,0,81,77,0,74,76,77, 79,83,0,79,86,0,83,79, 84,0,79,76,72,0,67,0]
    B=[69,0,72,69,0,64,68,69, 74,0,77,74,0,69,73,74, 71,0,74,71,0,68,71,74, 72,71,69,68,69,0,57,0]
    ca=[(48,60),(53,65),(43,59),(48,60)];cb=[(45,57),(50,62),(40,56),(45,57)]
    while k*b/2<18.4:
        t=k*b/2;hap=t>11.4;M=A if hap else B;C2=ca if hap else cb
        if 10<t<11.3:
            if k%2==0:s.n(t,40+(k%16),.2,.18,'pl',4)
        else:
            m=M[k%32]
            if m:s.n(t,m,.35,.27,'pl',7);s.n(t,m+12,.25,.09,'pl',9)
            r,c=C2[(k//8)%4]
            if k%4==0:s.n(t,r-(0 if k%8 else 12)+12,.3,.33,'pl',5)
            if k%4==2:
                for q in((0,4,7) if hap or (k//8)%4==2 else (0,3,7)):s.n(t,c+q,.2,.12,'pl',8)
        k+=1
    for i in range(6):
        t=2.6+(1-((2.6*2.2)%1)+i+.93)/2.2
        if t<5.2:s.kick(t,1);s.n(t,88,.3,.25,'pl',8)
    s.noise(7.4,2.8,.3,.03)
    for j,m in enumerate((72,76,79,84)):s.n(11.45+j*.07,m,1,.2,'pl',3)
    return s
def bell(s,t,g=.5):
    for m,q in((88,1),(95,.5),(100,.35),(104.3,.25)):s.n(t,m,1.6,g*q,'sin',2.6)
def box():
    s=S(18.6);bell(s,.05);bell(s,.3);b=60/140
    s.noise(0,5,.12,.3)
    for i in range(9):s.kick(.15+i*.349,.7) if i*.349<2.4 else None
    s.kick(2.6,1.1);s.noise(2.6,.5,.4,.3,'d');s.noise(2.7,2.2,.25,.5)
    for i in range(4):s.n(2.7+i*.6,52,.3,.35,'sq',8)
    bell(s,5);r=[40,40,43,38]
    for k in range(int(12.9/b)):
        t=5+k*b;s.kick(t,.75);k%2 and s.noise(t,.2,.25,.6,'d');s.hat(t+b/2,.09)
        for q in(0,.5,.75):s.n(t+q*b,r[(k//4)%4],.16,.32,'sq',9)
        if k%4==0:
            for m in(0,7,12):s.n(t,r[(k//4)%4]+12+m,.7,.12,'sq',4)
        if t>10.2:s.n(t+b/2,[76,79,83,88][k%4],.25,.16,'sq',6)
    for t in(5.05,6.75,8.45):s.kick(t+.12,1.3);s.noise(t+.1,.5,.45,.25,'d')
    for i in range(int(2.2/.045)):s.kick(10.3+i*.045,.18)
    s.noise(10.3,2.6,.35,.5);bell(s,10.35);bell(s,10.6);s.noise(12.75,.4,.3,.3);return s
def circus():
    s=S(18.4);b=.2;m=[72,71,70,71,70,69,68,0,67,66,65,66,65,64,63,0,60,0,64,0,67,0,72,0,71,69,67,65,62,0,67,0]
    def tune(a,z,g=1,tr=0):
        k=0
        while a+k*b<z:
            t=a+k*b
            if m[k%32]:s.n(t,m[k%32]+tr,.22,.24*g,'sq',8);s.n(t,m[k%32]+12+tr,.2,.1*g,'tri',8)
            if k%2==0:
                bs=[48,55,43,55][(k//2)%4];s.n(t,bs+tr,.18,.32*g,'tri',7)
                if (k//2)%2:s.n(t,64+tr,.14,.1*g,'sq',10);s.n(t,67+tr,.14,.1*g,'sq',10)
            k+=1
    tune(0,2.4)
    for i in range(46):s.add(2.5+i*.052,rg.standard_normal(1600)*np.exp(-np.arange(1600)/300),.05+.004*i)
    T=np.arange(int(2.4*sr))/sr;s.add(2.55,np.sin(2*np.pi*(130*T+42*T**2)+2*np.sin(2*np.pi*9*T))*.5,.25)
    T=np.arange(int(.8*sr))/sr;s.add(5,np.sin(2*np.pi*(520*T-230*T**2)+5*np.sin(2*np.pi*13*T))*np.exp(-T*3),.45);s.kick(5.3,1)
    for i,x in enumerate((67,66,65,64)):s.n(5.7+i*.32,x-12,.34 if i<3 else .7,.3,'sq',2.5)
    for i in range(40):s.add(7.25+i*.045,rg.standard_normal(1600)*np.exp(-np.arange(1600)/300),.08)
    s.noise(9.05,.7,.4,.5,'d');[s.n(9.05,x,1,.16,'sq',3) for x in(60,64,67,72)]
    tune(9.4,18.3,.8,2)
    for i in range(6):s.n(9.4+i*.5+.36,100,.7,.4,'sin',6);s.n(9.4+i*.5+.36,107,.5,.25,'sin',8)
    s.noise(9.4,1.6,.2,.6);return s
def pisa():
    s=S(17.8);b=.2;m=[64,67,71,72,71,67,64,62,64,67,69,71,69,67,66,64]
    k=0
    while k*b<17.4:
        t=k*b;hap=t>10.2
        if 5<t<7.4:
            if k%4==0:s.n(t,40,.5,.3,'tri',4)
        elif not 7.35<t<7.6:
            if k%3!=2:s.n(t,m[k%16]+(12 if hap else 0),.35,.2,'pl',7)
            if k%4==0:s.n(t,[40,45,43,47][(k//8)%4],.5,.38,'tri',4)
            if k%4==2:s.hat(t,.06)
            if hap and k%4==0:s.kick(t,.45)
        k+=1
    T=np.arange(int(2*sr))/sr;s.add(.3,np.sin(2*np.pi*(420*T-60*T**2)+3*np.sin(2*np.pi*5*T))*.4,.18)
    for t in(3.32,4.5):s.add(t,rg.standard_normal(900)*np.exp(-np.arange(900)/160),.35);s.n(t+.03,96,.12,.15,'sin',20)
    s.kick(5.88,1.4);s.noise(5.88,.3,.5,.3,'d')
    for t in(7.7,7.95):s.kick(t,1)
    for i in range(5):s.n(8.15+i*.09,84+i*2,.12,.3,'sq',14);s.kick(8.15+i*.09,.4)
    s.noise(8.5,1.2,.25,.08)
    for i,x in enumerate((76,79,84,88)):s.n(10.4+i*.08,x,.9,.25,'pl',3.5)
    return s
def serious(D,bpm,ch,kind,cuts,end):
    s=S(D);b=60/bpm;k=0
    while k*b<D-.3:
        t=k*b;c=ch[(k//8)%len(ch)]
        if k%8==0:
            for m in c:s.n(t,m,b*8+.5,.13,'pad')
            s.n(t,c[0]-12,b*7,.35,'tri',.7)
        if kind==0:
            if k%2==0:s.kick(t,.45)
            s.hat(t+b/2,.03);s.n(t,c[k%len(c)]+12,.3,.12,'pl',8);s.n(t+b/2,c[(k+2)%len(c)]+12,.25,.07,'pl',9)
        elif kind==1:
            if k%4==0:s.kick(t,.6)
            if k%4==2:s.noise(t,.2,.12,.4,'d')
            if k%2==0:s.n(t,c[(k//2*3)%len(c)]+12,1.2,.2,'pl',2.5)
        else:
            s.n(t,c[k%len(c)]+12,.6,.17,'pl',5)
            if k%4==0:s.kick(t,.35)
        k+=1
    for t in cuts:s.noise(max(0,t-.35),.5,.12,.2);s.kick(t,.8)
    for m in ch[0]:s.n(end+.3,m+12,2.5,.12,'pl',1.6)
    return s
def sat():
    s=serious(18.2,104,[(50,57,62,65),(46,53,58,62),(53,60,65,69),(48,55,60,64)],0,(2.8,6.1,9.4),12.9);s.noise(0,12.8,.1,.02);return s
def ezo():return serious(18,84,[(45,52,57,60),(41,48,53,57),(48,55,60,64),(43,50,55,59)],1,(3.1,6.2,9.3),12.7)
def kol():
    s=serious(18.4,120,[(48,55,60,64),(45,52,57,60),(41,48,53,57),(43,50,55,59)],2,(2.2,4.6,7.2,9.6,11.8),13.2)
    for i in range(6):s.kick(5.4+i*.12,.5)
    s.noise(7.2,2.4,.12,.2)
    return s
def jou():
    s=S(17);b=60/112;r=[33,33,36,31]
    for k in range(int(16.6/b)):
        t=k*b;on=t<11.8;m=r[(k//8)%4]+12
        s.kick(t,.75 if on else .4);k%2 and s.noise(t,.18,.18 if on else .08,.6,'d');s.hat(t+b/2,.06)
        for q in((0,.5,.75) if on else (0,)):s.n(t+q*b,m,.2,.26,'tri',7)
        if k%8==0:
            for x in(0,7,12,15):s.n(t,m+12+x,b*8,.07,'pad')
        if t>1.9:s.n(t+b/2,m+24+[0,7,3,10][k%4],.25,.07,'pl',8)
    t=0
    while t<11.6:s.kick(t,.16);s.noise(t,.04,.07,.5,'d');t+=.21
    for t,g in((1.9,1),(5,1.2),(8.1,1.5),(11.8,.9)):s.kick(t,g);s.noise(t,.5,.3*g,.2,'d')
    return s
for n in sys.argv[1:]:
    s=globals()[n]();a=s.a[:int(s.D*sr)];a[-int(.4*sr):]*=np.linspace(1,0,int(.4*sr));a=np.tanh(a/abs(a).max()*1.4)
    w=wave.open(n+'.wav','wb');w.setparams((1,2,sr,0,'NONE',''));w.writeframes((a/abs(a).max()*30000).astype('<i2').tobytes());w.close()
    subprocess.check_call(['ffmpeg','-y','-loglevel','error','-i',n+'.v.mp4','-i',n+'.wav','-filter_complex','[1]loudnorm=I=-15:TP=-1.5,aresample=44100[o]','-map','0:v','-map','[o]','-c:v','copy','-c:a','aac','-b:a','192k','-t',str(s.D),'-movflags','+faststart',n+'.mp4'])
