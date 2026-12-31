# უსაფრთხო ადგილის შემოწმება: DOM და SVG ტექსტი
import json,os,sys
from playwright.sync_api import sync_playwright
O=json.load(open('segs4.json'))
JS='''()=>{const out=[];const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);while(w.nextNode()){const n=w.currentNode;if(!n.textContent.trim()||['SCRIPT','STYLE'].includes(n.parentElement.tagName))continue;let e=n.parentElement,o=1;while(e){const c=getComputedStyle(e);if(c.display=='none'||c.visibility=='hidden')o=0;o*=+c.opacity;e=e.parentElement}if(o<.3)continue;const r=document.createRange();r.selectNodeContents(n);for(const b of r.getClientRects()){if(b.width<2)continue;const bad=(b.top<296||b.bottom>1640||b.left<20||(b.bottom>830&&b.right>862)||b.right>1062)&&b.top<1920&&b.bottom>0&&b.left<1080&&b.right>0;if(bad)out.push([n.textContent.trim().slice(0,26),Math.round(b.left),Math.round(b.top),Math.round(b.right),Math.round(b.bottom)])}}return out}'''
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':1080,'height':1920})
    for n in sys.argv[1:] or O:
        g.goto('file://'+os.path.abspath(n+'.html'));g.wait_for_timeout(300);seen={}
        t=0
        while t<O[n]['D']:
            g.evaluate(f'seek({t})')
            for x in g.evaluate(JS):seen.setdefault(x[0],(round(t,1),x[1:]))
            t+=.4
        print(n,seen)
