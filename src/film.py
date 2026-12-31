import sys,os,subprocess
from playwright.sync_api import sync_playwright
def go(name,stills=None):
    with sync_playwright() as p:
        b=p.chromium.launch();g=b.new_page(viewport={'width':1080,'height':1920});g.on('pageerror',lambda e:print(name,'ERR',e));g.goto('file://'+os.path.abspath(name+'.html'))
        g.evaluate("Promise.all([document.fonts.load('900 50px N','აA'),document.fonts.load('800 50px N','აA'),document.fonts.load('500 50px S','ა'),document.fonts.load('800 50px S','ა'),...[...document.images].map(i=>i.decode())])");g.evaluate('seek(0)');g.wait_for_timeout(300);D=g.evaluate('D')
        if stills:
            for i,t in enumerate(stills):g.evaluate(f'seek({t})');g.wait_for_timeout(60);g.screenshot(path=f's-{name}-{i}.jpg',type='jpeg',quality=80)
            subprocess.check_call(['ffmpeg','-y','-loglevel','error']+sum([['-i',f's-{name}-{i}.jpg'] for i in range(len(stills))],[])+['-filter_complex',f'hstack={len(stills)},scale={len(stills)*290}:-1',f'sh-{name}.jpg']);return
        f=subprocess.Popen(f'ffmpeg -y -loglevel error -f image2pipe -c:v mjpeg -framerate 30 -i - -c:v libx264 -crf 18 -preset veryfast -pix_fmt yuv420p {name}.v.mp4'.split(),stdin=subprocess.PIPE)
        for n in range(round(D*30)):g.evaluate(f'seek({n/30})');f.stdin.write(g.screenshot(type='jpeg',quality=92))
        f.stdin.close();assert f.wait()==0;print(name,D)
if __name__=='__main__':
    S={'jou':[0,1.2,3.4,6.5,9.8,14],'sat':[0,1.2,3,8,10,16],'ezo':[0,1.5,3.5,7,10,16],'kol':[0,.8,2.5,5.5,9.5,16],'box':[1,3.4,5.9,7.6,9.4,11.4,16],'circus':[1,3.6,6,8.4,11.6,16],'pisa':[1.8,4.3,6.6,8.4,9.6,11.6,16],'dark':[1,2.5,5.6,6.8,8.6,11.6,16],'silent':[1,3.4,6,9.2,10.6,13.6,17],'supra':[0,3.6,6.4,8,10.6,15],'event':[1,3.6,6.3,8.2,10.5,15],'trio':[1,3.5,5.8,8.6,10,14],'termo':[0,3,5.5,7.4,9.6,11.6,15],'chat':[0,3.3,6.4,8.6,11.8,16],'weather':[.5,5.5,7.3,10.9,15],'game':[.3,2.5,4.8,7.6,10.2,11.9,15],'letter':[0,4.2,9.6,12.8,17]}
    import json,os
    if os.path.exists('segs4.json'):
        for n,o in json.load(open('segs4.json')).items():S[n]=[0]+[round((a+b)/2,2) for a,b in zip(o['V'],o['V'][1:])]+[round(o['V'][-1]+.9,2),o['D']-.1]
    for a in sys.argv[2:]:go(a,S[a] if sys.argv[1]=='s' else None)
