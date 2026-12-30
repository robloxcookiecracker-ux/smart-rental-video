import film,sys,subprocess as sp
n=sys.argv[1];film.go(n+'3')
side={'box':'mirror','letter':'fixed:color=0x8C2F2B'}.get(n,'smear')
top='fixed:color=0x8C2F2B' if n=='letter' else 'smear'
sp.check_call(['ffmpeg','-nostdin','-y','-loglevel','error','-i',n+'3.v.mp4','-i',n+'3.wav','-vf',f'fillborders=left=22:right=80:mode={side},fillborders=top=191:mode={top}','-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',f'../smart-rental-video/{n}-q.mp4'])
