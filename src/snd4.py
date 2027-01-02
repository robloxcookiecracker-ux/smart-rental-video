# მუსიკა ახალი ვიდეოებისთვის: თითოს თავისი ტემპი, კილო და საკრავი. python3 snd4.py სახელი
import sys,json,numpy as np,subprocess
_a=sys.argv;sys.argv=['x'];exec(open('snd.py').read().split("for n in sys.argv[1:]:")[0]);sys.argv=_a
O=json.load(open('segs4.json'))
# (bpm, აკორდები, საკრავი მელოდიის, ბასი, დრამი, რიტმი)
G=dict(
game4=(150,[(57,60,64),(53,57,60),(55,59,62),(52,56,59)],'sq','tri','chip',.5),
weather4=(126,[(60,64,67),(57,60,64),(65,69,72),(67,71,74)],'pl','tri','pop',.5),
silent4=(176,[(60,64,67),(60,64,67),(65,69,72),(67,71,74)],'pl','pl','rag',.5),
rebar=(100,[(50,57,62),(50,57,62),(53,60,65),(48,55,60)],'tri','tri','ind',.5),
race=(160,[(57,61,64),(62,66,69),(64,68,71),(57,61,64)],'sq','tri','race',.5),
duel2=(138,[(50,53,57),(50,55,58),(48,52,57),(50,53,57)],'sq','tri','race',.5),
duel3=(118,[(57,60,64),(55,59,62),(53,57,60),(52,56,59)],'pl','tri','tribal',.5),
duel4=(104,[(48,51,55),(44,48,51),(46,50,53),(43,47,50)],'sin','tri','trap',.5),
duel5=(132,[(60,64,67),(65,69,72),(62,65,69),(67,71,74)],'pl','tri','pop',.5),
duel6=(146,[(62,66,69),(67,71,74),(69,73,76),(62,66,69)],'tri','tri','race',.5),
duel7=(122,[(58,62,65),(63,67,70),(60,63,67),(65,69,72)],'sq','sin','pop',.5),
duel8=(110,[(64,67,71),(60,64,67),(57,60,64),(62,66,69)],'pl','sin','soft',.5),
duel9=(126,[(52,55,59),(48,52,55),(50,54,57),(47,51,54)],'sq','tri','lofi',.5),
wild=(92,[(50,53,57),(48,52,55),(46,50,53),(50,53,57)],'pl','pad','tribal',1),
vibro=(72,[(52,59,64,67),(48,55,60,64),(45,52,57,60),(47,54,59,63)],'sin','pad','none',1),
saw=(88,[(57,60,64,67),(62,65,69,72),(55,59,62,65),(60,64,67,71)],'pl','tri','lofi',1),
path=(108,[(65,69,72),(62,65,69),(58,62,65),(60,64,67)],'pl','sin','soft',.5),
tarot=(76,[(57,60,64),(56,59,64),(53,57,60),(52,56,59)],'sin','pad','bell',1),
search=(96,[(53,56,60,63),(49,53,56,60),(51,55,58,61),(48,51,55,58)],'sin','tri','trap',.5),
plan=(116,[(55,59,62),(60,64,67),(57,60,64),(62,66,69)],'tri','sin','click',.5),
chat4=(84,[(57,60,64,67),(53,57,60,64),(55,59,62,65),(52,55,59,62)],'pl','pad','lofi',1))
def make(n):
    o=O[n];s=S(o['D']);bpm,ch,ld,bs,dr,st=G[n];b=60/bpm;pay=o['V'][-1] if n!='chat4' else o['V'][5];r=np.random.default_rng(sum(map(ord,n)))
    pat=r.integers(0,4,16)
    for k in range(int(o['D']/(b*st))+1):
        t=k*b*st;beat=t/b;c=ch[int(beat//4)%len(ch)];q=beat%4;hot=t>=pay
        if k%int(4/st)==0:
            if bs=='pad':
                for m in c:s.n(t,m-12 if dr=='none' else m,4*b+.3,.1,'pad')
            s.n(t,c[0]-24,3*b,.28,'tri',2)
        if bs!='pad' and (beat*2)%2==0:s.n(t,c[0]-12+(7 if q in(1,3) and dr in('rag','race','pop') else 0),.8*b,.3,bs,6)
        if dr=='rag':
            if q in(1,3) or (beat*2)%2==1:
                for m in c:s.n(t,m,.18,.1,'pl',12)
        vol={'sq':.09,'tri':.12,'pl':.15,'sin':.14}[ld]*(1.2 if hot else 1)
        i=pat[k%16]
        if i<3 or hot:s.n(t,c[i%len(c)]+(24 if dr in('bell','none') else 12),.9*b*st+.15,vol,ld,3 if ld=='sin' else 6)
        on=lambda x:abs(q-x)<.01
        if dr in('pop','race','chip'):
            if on(0) or on(2) or (dr=='race' and q%1==0):s.kick(t,.5)
            if on(1) or on(3):s.noise(t,.14,.14,.5,'d')
            s.hat(t,.04)
        if dr=='ind':
            if on(0) or on(1.5) or on(2.5):s.kick(t,.7)
            if on(1) or on(3):s.noise(t,.2,.2,.7,'d');s.n(t,86,.2,.08,'sq',18)
        if dr=='tribal':
            s.kick(t,.6 if q in(0,3) else .3);s.n(t+b*.5,45,.2,.25,'sin',12);s.noise(t+b*.75,.08,.06,.6,'d')
        if dr in('lofi','trap'):
            if on(0) or on(2.5 if dr=='trap' else 2):s.kick(t,.5)
            if on(2 if dr=='trap' else 1) or on(3 if dr=='lofi' else 9):s.noise(t,.16,.11,.4,'d')
            for z in range(4 if dr=='trap' and q==3 else 2):s.hat(t+z*b*st/2,.03)
        if dr=='soft' and q%1==0:s.noise(t,.07,.07,.6,'d');on(0) and s.kick(t,.35)
        if dr=='click':
            s.n(t,96,.03,.09,'sin',60);q in(0,2) and s.kick(t,.4)
    for t in o['V'][1:]:s.noise(max(0,t-.28),.4,.13,.25);s.kick(t,.45)
    s.noise(o['ph'],.45,.2,.3)                                    # ნომრების ზოლი
    s.noise(max(0,pay-.7),.75,.2,.35);s.kick(pay,1.1)             # პასუხი
    for i,m in enumerate(ch[0][:3]):s.n(pay+.05+i*.07,m+24,1.1,.16,'pl',3)
    V=o['V']
    if n in('rebar',):
        for t in(V[1]+.4,V[2]+.4,V[5]+.1):s.noise(t,.6,.16,.6);s.n(t+.55,38,.4,.4,'sin',8)
    if n=='race':
        for i,t in enumerate((V[2]-.9,V[2]-.6,V[2]-.3,V[2])):s.n(t,76 if i<3 else 88,.18,.3,'sq',4)
    if n[:4]=='duel' and n!='duel2':
        s.noise(V[1]*.42-.05,.25,.2,.3);s.noise(V[1]+.2,.3,.25,.3);s.kick(V[1]+.5,1)
        for i in range(3):s.n(V[2]-.75+i*.25,76,.12,.28,'sq',9)
        s.n(V[2],88,.4,.28,'sq',4)
        f={'duel3':62,'duel4':34,'duel5':90,'duel6':170,'duel7':120,'duel8':0,'duel9':74}[n]
        if f:
            T=np.arange(int((V[4]-V[2]-.2)*sr))/sr;w=np.sign(np.sin(2*np.pi*f*T))*.4+np.convolve(rg.standard_normal(len(T)),np.ones(8)/8,'same')*.5;s.add(V[2]+.2,w*np.minimum(1,T/.2),.06)
        if n=='duel3':
            T=np.arange(int(2.3*sr))/sr;s.add(V[4],np.sign(np.sin(2*np.pi*(38+4*T)*T))*T/2.3,.16);s.noise(V[5]+.1,.9,.5,.08,'d');s.kick(V[5]+.12,1.4)
        if n=='duel4':
            [s.kick(V[2]+.35+i*.67,1) for i in range(3)];s.noise(V[5]+.03,.35,.25,.5);s.n(V[5]+.3,84,.6,.25,'pl',4);s.n(V[5]+.42,91,.8,.25,'pl',4)
        if n=='duel5':
            [s.n(V[2]+.2+i*(V[3]+.5-V[2])/7+.2,86,.25,.16,'tri',12) for i in range(7)];s.noise(V[5]+.1,.12,.6,.9,'d');s.noise(V[5]+.2,.1,.5,.9,'d')
        if n=='duel6':
            s.noise(V[5]+.05,.3,.5,.5,'d');T=np.arange(int(.8*sr))/sr;s.add(V[5]+.15,np.sin(2*np.pi*(900*T-420*T**2))*(1-T/.8),.2);[s.n(V[5]+.95+i*.87,50+i*5,.3,.35,'sin',6) for i in range(3)]
        if n=='duel7':
            [s.n(V[2]+.6+R0[i]*4,68+R0[-i]*24,.08,.12,'sin',20) for i in range(30)];[s.kick(V[4]+.5+i*.09,.25+i*.03) for i in range(16)];s.noise(V[5]+.1,.4,.3,.4)
        if n=='duel8':
            s.noise(0,V[5],.1,.02);[s.n(V[4]+.4+i*.12,92-i,.25,.1,'sin',9) for i in range(9)];[s.n(V[5]+.02+i*.03,96+i*3,.5,.14,'sin',7) for i in range(5)];s.noise(V[5],.15,.35,.9,'d')
        if n=='duel9':
            s.n(V[1]+.1,40,.5,.4,'sin',6);[s.n(V[3]+i*.045,72+i%12,.07,.1,'sq',20) for i in range(24)];s.n(V[4]+.35,88,.7,.25,'sin',4);s.n(V[5]+.3,55,.4,.3,'sq',5);s.n(V[5]+.6,50,.6,.3,'sq',4)
    if n=='duel2':
        for i in range(3):s.n(V[2]-2.1+i*.7,76,.18,.35,'sq',5)
        s.n(V[2],88,.5,.35,'sq',3);s.noise(.7,.25,.2,.3)
        for i in range(5):s.n(V[5]+.3+i*.16,62+i*4,.16,.3,'sq',6);s.noise(V[5]+.3+i*.16,.15,.2,.2);s.kick(V[5]+.3+i*.16,.8)
        T=np.arange(int((V[4]-V[2]-.2)*sr))/sr;s.add(V[2]+.2,np.sign(np.sin(2*np.pi*46*T))*.5*np.minimum(1,T/.2),.07)
    if n=='wild':
        for i in range(12):
            t=i*.62+.2;t<V[3] and s.noise(t,.12,.12,.35,'d')
        s.noise(V[4]+.3,2.2,.25,.02);s.noise(V[5],1.4,.3,.1)
    if n=='vibro':
        T=np.arange(int((V[5]-V[3]-.6)*sr))/sr;s.add(V[3]+.75,np.sign(np.sin(2*np.pi*58*T))*.5*np.minimum(1,T/.2),.13)
        for i in range(40):s.n(V[4]+R0[i]*2.6,70+R0[-i]*24,.09,.12,'sin',20)
    if n=='saw':
        T=np.arange(int((V[5]+.35-V[3]-.15)*sr))/sr;x=rg.standard_normal(len(T));s.add(V[3]+.15,(np.sin(2*np.pi*190*T)*.4+np.convolve(x,np.ones(6)/6,'same')*.6)*np.minimum(1,T/.3),.11)
    if n=='path':s.noise(V[3],1.8,.12,.6);s.noise(V[3]+.9,1.7,.2,.05);s.kick(V[5]+.3,1.2)
    if n=='tarot':
        for t in(V[1]+.3,V[2]+.3,V[4]+.1):s.noise(t,.25,.2,.5);[s.n(t+.2+i*.06,81+i*4,.8,.08,'sin',4) for i in range(4)]
    if n=='search':
        for k in(1,2,3):
            for i in range(20):s.add(V[k]+i*.045,rg.standard_normal(400)*np.exp(-np.arange(400)/70),.05)
    if n=='chat4':
        for i,t in enumerate(V):s.n(t,84 if i%2==0 else 76,.12,.4,'sin',22);s.n(t+.07,79 if i%2==0 else 83,.16,.32,'sin',18)
    if n=='silent4':
        t=.45
        while t<V[1]-.2:s.kick(t,.9);s.noise(t,.08,.2,.7,'d');t+=1/2.2
    return s
R0=np.random.default_rng(1).random(60)
if __name__=='__main__':
    for n in sys.argv[1:]:
        s=make(n);a=s.a[:int(s.D*sr)];f=int(.35*sr);a[-f:]*=np.linspace(1,0,f);a=np.tanh(a/abs(a).max()*1.5);a=a/abs(a).max()*30000
        w=wave.open(n+'.wav','wb');w.setparams((1,2,sr,0,'NONE',''));w.writeframes(a.astype('<i2').tobytes());w.close();print(n,'ok')
        subprocess.check_call(['ffmpeg','-nostdin','-y','-loglevel','error','-i',n+'.v.mp4','-i',n+'.wav','-map','0:v','-map','1:a','-af','loudnorm=I=-16:TP=-1.5,aresample=44100','-c:v','copy','-c:a','aac','-b:a','192k','-t',str(s.D),'-movflags','+faststart',f'../v1-{n}.mp4'])
