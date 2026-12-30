import re
CSS='''<style>#end{display:none!important}#sc{position:absolute;inset:0;transform-origin:0 0}#chip,#q{position:absolute;top:122px;font-size:42px;line-height:1;padding:10px 20px 12px;white-space:nowrap;z-index:20}#chip{left:60px;background:#17191C;color:#FFC400}#q{left:372px;background:#fff;color:#111}#sh{position:absolute;left:0;top:1190px;width:1080px;height:740px;z-index:15;padding:22px 60px;font-size:142px;line-height:1.08;white-space:nowrap}#sh small{display:block;font-size:38px;margin-top:16px;font-weight:700}</style>'''
def ov(q,bg,fg,sub):return f'<div id=chip>557 21 65 42</div><div id=q>{q}</div>'+(f'<div id=sh style="background:{bg};color:{fg}">557 21 65 42<br>555 57 00 99<small><img src=logo.png style="width:150px;vertical-align:middle;margin-right:20px">{sub}</small></div>' if bg else '')
MAP='''const MP=%s,mp=t=>{for(let i=MP.length-1;i>=0;i--){const[a,b]=MP[i];if(t>=a){const n=MP[i+1];return n?Math.min(b+(t-a)*(n[2]-b)/(n[0]-a),n[2]):b+(t-a)}}return 0};'''
def build(n,D,q,sheet,wrap,edits,mapp,post):
    h=open(n+'.html').read();h=h.replace('<div id=end',CSS+ov(q,*sheet)+'<div id=end',1)
    h=re.sub(r'const D=[\d.]+','const D='+str(D),h,1)
    for a,b in edits:
        assert a in h,(n,a);h=h.replace(a,b)
    if wrap:
        a,b=wrap;assert a in h and b in h,(n,'wrap');h=h.replace(a,'<div id=sc>'+a,1).replace(b,b+'</div>',1)
    h=h.replace('</script>\n<script src','</script><script src')
    i=h.rindex('</script>');tail='\n'
    if mapp:tail+=MAP%mapp
    tail+='const s0=seek;window.seek=t=>{s0('+('mp(t)' if mapp else 't')+');'+post+'};'
    open(n+'2.html','w').write(h[:i]+tail+h[i:])
SH=lambda a:f"const e=eo(P(t,{a},.45));sh.style.transform='translateY('+(1-e)*760+'px)';"
# map rows: new start, old at start, old at END of previous piece
build('box',13.4,'ვინ მოიგებს? 🥊',('#D81E2C','#fff','სატკეპნები დღიურად. მოგიტანთ'),('<svg id=v class=a width=1080 height=1920></svg>','<svg id=v class=a width=1080 height=1920></svg>'),[("'სატკეპნი 1 : 0 მიწა'","'სატკეპნი 1 : 0 მიწა'")],
 '[[0,.17,0],[2.05,2.6,2.5],[3.3,5,4.4],[4.85,6.7,6.65],[6.1,8.4,8.35],[10.4,10.3,10.25]]',
 SH(7.4)+"sc.style.transform='translateY('+-235*e+'px)';if(t>7.7&&t<10.4){const c=(t-7.9)/.84,n=Math.max(1,3-Math.floor(Math.max(0,c)));ti.innerHTML='დაეცემა?';kg.textContent=n;kg.style.opacity=1;kg.style.transform='scale('+(1.5-.5*eo(C(Math.max(0,c)%1*3)))+')';kg.style.top='300px';kg.style.left='760px'}else{kg.style.top='590px';kg.style.left='60px'}")
build('pisa',14,'გასწორდება? 🤔',('#fff','#0F4C9C','კოლონის ყალიბები ქირით. მოგვწერე ზომა'),('<svg id=v class=a width=1080 height=1920></svg>','<svg id=v class=a width=1080 height=1920></svg>'),[("M0 1400H1080","M-600 1400H1800"),("Array.from({length:18},(_,i)=>'<path d=\"M'+(i*64)","Array.from({length:40},(_,i)=>'<path d=\"M'+(i*64-600)"),("<body>","<style>#v{overflow:visible}</style><body>"),("<rect width=\"1080\" height=\"1920\" fill=\"#0F4C9C\"/>","<rect x=\"-600\" y=\"-600\" width=\"2400\" height=\"3000\" fill=\"#0F4C9C\"/>"),("const grid='<g stroke=\"#fff\" stroke-opacity=\".16\" stroke-width=\"2\">'+Array.from({length:28},(_,i)=>'<path d=\"M'+i*40+' 0V1920\"/>').join('')+Array.from({length:49},(_,i)=>'<path d=\"M0 '+i*40+'H1080\"/>').join('')","const grid='<g stroke=\"#fff\" stroke-opacity=\".16\" stroke-width=\"2\">'+Array.from({length:60},(_,i)=>'<path d=\"M'+(i*40-600)+' -600V2400\"/>').join('')+Array.from({length:75},(_,i)=>'<path d=\"M-600 '+(i*40-600)+'H1800\"/>').join('')")],
 '[[0,.9,0],[1.35,2.4,2.35],[3.7,5,4.9],[6.2,7.4,7.3],[11.1,10.2,10.1]]',
 SH(7.4)+"const z=1-.3*e;sc.style.transform='translate('+150*e+'px,'+190*e+'px) scale('+z+')';if(t>7.4&&t<11.1){ti.innerHTML='რამდენ<br>გრადუსს აჩვენებს?';ti.style.fontSize='92px';an.textContent=(Math.abs(Math.sin(t*5.3))*9).toFixed(1)+'°';an.style.color='#FFD23F';an.style.top='700px'}else{ti.style.fontSize='112px';if(t>=11.1){ti.innerHTML='0.0°. სწორია!';an.textContent='';}}")
build('event',13.8,'დაბრუნდებიან? 👀',('#FF2E88','#07040F','გამათბობლები ივენთისთვის, დღიურად'),('<canvas id=c class=a width=1080 height=1920></canvas>','<canvas id=c class=a width=1080 height=1920></canvas>'),[],
 '[[0,.3,0],[1.75,2.2,2.15],[3.5,5.4,5.2],[6.1,7.2,7.15],[10.7,8.8,8.75]]',
 SH(7.6)+"sc.style.transform=hs.style.transform='translateY('+-330*e+'px)';if(t>7.9&&t<10.7)h1.innerHTML='თბება...<br>მოვლენ?'")
build('trio',13.6,'სამივეს გაათბობს? 🤨',('#fff','#111','გამათბობელი დღიურად. მოგიტანთ'),None,[('TT=[2.7,4.9,7.1]','TT=[1.8,4.0,9.1]'),("t<2.5?","t<1.75?"),("t<9.2?'1 გამათბობელი...'","t<6.3?'1 გამათბობელი...':t<9.1?'სუფრა ისევ ცივა...':t<11?'და ბოლოს...'"),("t>9.2?'scale('+mix(1.3,1,eo(P(t,9.2,.2)))","t>11?'scale('+mix(1.3,1,eo(P(t,11,.2)))"),("if(t>9.2)a=0","if(t>11)a=0"),("P(t,11.2,.4)","P(t,99,.4)"),("if(t>11.2)","if(t>99)"),("y=mix(fy,Y[i]+168,p)-Math.sin(p*Math.PI)*(i?130:0)","y=mix(fy,Y[i]+168,p)-Math.sin(p*Math.PI)*(i?130:0)"),('<div id=ps></div><div id=ht class=a style="width:270px;height:203px;z-index:5"></div>','<div id=sc><div id=ps></div><div id=ht class=a style="width:270px;height:203px;z-index:5"></div></div>')],None,
 SH(6.2)+"const z=1-.29*e;sc.style.transform='translate('+145*e+'px,'+(300-300*z)*1+'px) scale('+z+')'")
h=open('letter.html').read()
build('letter',14,'რას უპასუხებს? 🎅',(None,None,None),None,[
 ("[[-1.2,1.0,'ძვირფასო თოვლის ბაბუა!',58,46],[1.3,1.1,'წელს კარგად ვიქცეოდი:',149,46],[2.8,1.1,'ცემენტი ხელით ავიტანე.',240,46],[4.5,.8,'გთხოვ, მომიტანე:',422,46],[5.7,.7,'გამათბობელი',558,250,'heater'],[7.1,.8,'ნესტის საშრობი',694,250,'dryer'],[8.5,.7,'გენერატორი',830,250,'gen']]",
  "[[-1.1,1.5,'ძვირფასო თოვლის ბაბუა!',58,46],[1.8,1.2,'ცემენტი ხელით ავიტანე.',149,46],[3.5,1,'გთხოვ, მომიტანე:',240,46],[5.05,.6,'გამათბობელი',352,250,'heater'],[6.15,.8,'ნესტის საშრობი',474,250,'dryer'],[7.5,.6,'გენერატორი',596,250,'gen']]"),
 ('left:60px;top:985px;font-size:80px','left:60px;top:1045px;font-size:80px'),('left:60px;top:1105px;font-size:170px','left:60px;top:1145px;font-size:170px'),
 ('<div class=red id=r3 style="left:520px;top:1325px;font-size:46px">თოვლის ბაბუა</div>','<div class=red id=r3 style="left:56px;top:730px;font:900 142px/1.1 N;font-stretch:75%">557 21 65 42<br>555 57 00 99</div><img id=lg src=logo.png style="position:absolute;left:705px;top:610px;width:195px;transform:rotate(6deg)">'),
 ('rev(r1,P(t,10,.8));const b=P(t,11,.22)','rev(r1,P(t,11,.7));const b=P(t,12.0,.22)'),('rev(r3,P(t,11.8,.7))','rev(r3,P(t,8.5,1.1))'),('t>11.2&&t<11.5','t>12.15&&t<12.5')],None,
 "lg.style.opacity=P(t,8.4,.3);const k=mix(1.42,1,eo(P(t,.1,1.6)));p.style.transform+=' scale('+k+')';p.style.transformOrigin='4% 6%';if(t>9.6&&t<11.1)r3.style.transform='scale('+(1+.03*Math.sin(t*14))+')';else r3.style.transform=''")
