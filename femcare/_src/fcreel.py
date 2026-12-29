# -*- coding: utf-8 -*-
import sys,os,subprocess,math
import numpy as np
from PIL import Image,ImageDraw
import fc
from fc import PAL,PO,LO,T,wrap,rrect,check,heart_line,logo
W,H,FPS=1080,1920,30
SL=1.25
def ease(x):
    x=max(0.0,min(1.0,x));return x*x*(3-2*x)
def eout(x):
    x=max(0.0,min(1.0,x));return 1-(1-x)**3
def pop(a,t0,d=0.5):return ease((a-t0)/d)
def fade(L,k):
    if k<1:L.putalpha(L.getchannel('A').point(lambda v:int(v*k)))
def words(L,a,lines,font,y,col,hl=(),hcol=None,t0=0.2,step=0.11,gap=1.2,maxw=880):
    d=ImageDraw.Draw(L);wi=0;ls=[]
    for ln in lines:ls+=wrap(ln,font,maxw)
    for li,ln in enumerate(ls):
        ws=ln.split(' ');tot=sum(d.textlength(w+' ',font=font) for w in ws)-d.textlength(' ',font=font)
        x=W/2-tot/2;yy=y+li*font.size*gap
        for w in ws:
            k=ease((a-t0-wi*step)/0.45);dy=int((1-eout((a-t0-wi*step)/0.55))*40)
            c=hcol if (hcol and w.strip('¿?.,!¡:') in hl) else col
            tmp=Image.new('RGBA',(W,H),(0,0,0,0));T(tmp,(x,yy+dy),w,font,c,'la');fade(tmp,k);L.alpha_composite(tmp)
            x+=d.textlength(w+' ',font=font);wi+=1
    return y+len(ls)*font.size*gap
def hook(kick,lines,hl,sub=None):
    def f(L,a,P):
        T(L,(W//2,330),kick,PO(32,'Medium'),(*P['gold'],int(255*ease(a/0.6))),'ma',sp=6)
        y=words(L,a,lines,LO(104,False,700),480,P['ink'],hl,P['acc'])
        if sub:
            tmp=Image.new('RGBA',(W,H),(0,0,0,0));
            for i,l in enumerate(wrap(sub,LO(42,True),820)):T(tmp,(W//2,y+30+i*60),l,LO(42,True),P['mut'],'ma')
            fade(tmp,pop(a,1.2));L.alpha_composite(tmp)
    return f
def points(title,items,ts=None):
    def f(L,a,P):
        words(L,a,[title],LO(64,False,700),360,P['ink'],t0=0.1,step=0.09)
        n=len(items);gapy=min(240,1000//n)
        for i,it in enumerate(items):
            k=pop(a,(ts[i] if ts else 0.9+i*1.1));y=560+i*gapy;x=int(100-(1-eout(k))*140)
            tmp=Image.new('RGBA',(W,H),(0,0,0,0))
            ls=wrap(it,PO(42,'Medium'),640);h=max(150,60+len(ls)*58)
            rrect(tmp,(x,y,x+880,y+h),38,P['card']);check(tmp,x+84,y+h//2,32,P)
            for j,l in enumerate(ls):T(tmp,(x+150,y+h//2-(len(ls)-1)*29+j*58),l,PO(42,'Medium'),P['ink'],'lm')
            fade(tmp,k);L.alpha_composite(tmp)
    return f
def statement(lines,hl,sub=None,y=560,size=86):
    def f(L,a,P):
        heart_line(L,W//2,1250,9,(*P['acc'],70),4)
        yy=words(L,a,lines,LO(size,False,700),y,P['ink'],hl,P['acc'],t0=0.1)
        if sub:
            tmp=Image.new('RGBA',(W,H),(0,0,0,0))
            for i,l in enumerate(wrap(sub,PO(38),800)):T(tmp,(W//2,yy+34+i*56),l,PO(38),P['mut'],'ma')
            fade(tmp,pop(a,1.4));L.alpha_composite(tmp)
    return f
def split(title,left,right,ts=None):
    def f(L,a,P):
        words(L,a,[title],LO(70,False,700),380,P['ink'],t0=0.1)
        big=any(len(wrap(t,PO(44),780))>3 for _,t in (left,right))
        y=560
        for k,(ttl,txt) in enumerate([left,right]):
            kk=pop(a,(ts[k] if ts else 0.9+k*1.8));tmp=Image.new('RGBA',(W,H),(0,0,0,0))
            fs,lh=(40,54) if big else (44,62)
            ls=wrap(txt,PO(fs),780);hh=120+len(ls)*lh+36 if big else 340
            if big and k==0:y=500
            rrect(tmp,(100,y,980,y+hh),40,P['card']);T(tmp,(150,y+44),ttl,PO(36,'Bold'),P['acc'] if k==0 else P['gold'],'la',sp=3)
            for j,l in enumerate(ls):T(tmp,(150,y+120+j*lh),l,PO(fs),P['ink'],'la')
            fade(tmp,kk);L.alpha_composite(tmp);y+=hh+(50 if big else 60)
    return f
CLOSE_T=9.5
def render(name,pal,scenes,kick,music=None,voice=None,seed=3,dur_override=None):
    """scenes: list of (dur_unscaled,fn). cierre fijo al final."""
    P=PAL[pal];BG=fc.bg(W,H,pal,seed)
    CL=fc.closing(W,H,pal).convert('RGBA')
    sc=[];t=0
    for d,fn in scenes:
        dd=d*SL if not dur_override else d;sc.append((t,t+dd,fn));t+=dd
    body=t;total=body+CLOSE_T
    def frame(tt):
        im=BG.copy()
        if tt>=body-0.01:
            k=ease((tt-body)/0.7);L=Image.new('RGBA',(W,H),(0,0,0,0))
            # última escena sale; cierre entra
            if k<1:
                s0,s1,fn=sc[-1];S=Image.new('RGBA',(W,H),(0,0,0,0));fn(S,(s1-s0)/(1 if dur_override else SL)-0.01,P);fade(S,1-k);im.alpha_composite(S.crop((0,0,W,1400)),(0,230))
            c=CL.copy();fade(c,k);im.alpha_composite(c);return im.convert('RGB')
        si=0
        for i,s in enumerate(sc):
            if tt>=s[0]:si=i
        s0,s1,fn=sc[si];a=(tt-s0)/(1 if dur_override else SL);dur=(s1-s0)/(1 if dur_override else SL)
        S=Image.new('RGBA',(W,H),(0,0,0,0))
        fn(S,a,P);kk=(1-ease((a-(dur-0.35))/0.35)) if si<len(sc)-1 else 1
        if si==len(sc)-1:kk=1
        fade(S,kk);im.alpha_composite(S.crop((0,0,W,1400)),(0,230))
        return im.convert('RGB')
    D='/home/claude/fem/out/';N=int(total*FPS)
    if os.environ.get('STILLS'):
        ims=[frame(float(x)).resize((324,576)) for x in os.environ['STILLS'].split(',')]
        sh=Image.new('RGB',(324*len(ims),576));[sh.paste(im,(i*324,0)) for i,im in enumerate(ims)];sh.save(D+name+'_still.png');return total
    sil=D+name+'_sil.mp4'
    pr=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','20','-preset','veryfast','-pix_fmt','yuv420p',sil],stdin=subprocess.PIPE)
    for f in range(N):pr.stdin.write(frame(f/FPS).tobytes())
    pr.stdin.close();pr.wait()
    out=D+name+'.mp4'
    if voice:
        subprocess.run(['ffmpeg','-y','-loglevel','error','-i',sil,'-i',voice,'-stream_loop','-1','-i','/home/claude/reels/music/lofi.mp3','-filter_complex',f'[1:a]adelay=500|500,volume=1.0[v];[2:a]volume=0.13,afade=t=in:d=1,afade=t=out:st={total-1.5}:d=1.2[m];[v][m]amix=inputs=2:duration=longest:normalize=0[a]','-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','160k','-t',str(total),out],check=True)
    else:
        subprocess.run(['ffmpeg','-y','-loglevel','error','-i',sil,'-stream_loop','-1','-i','/home/claude/reels/music/'+(music or 'motiv')+'.mp3','-filter_complex',f'[1:a]volume=0.5,afade=t=in:d=1,afade=t=out:st={total-1.5}:d=1.2[a]','-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','160k','-shortest',out],check=True)
    return total
