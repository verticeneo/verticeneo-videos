# -*- coding: utf-8 -*-
import math, numpy as np, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter
G='/usr/share/fonts/truetype/google-fonts/'
def PO(s,w='Regular'): return ImageFont.truetype(G+f'Poppins-{w}.ttf',s)
def LO(s,it=False,wt=500):
    f=ImageFont.truetype(G+('Lora-Italic-Variable.ttf' if it else 'Lora-Variable.ttf'),s)
    try:f.set_variation_by_axes([wt])
    except Exception:pass
    return f
PAL={
 'choco':dict(bg=(24,13,9),glow=(86,42,25),ink=(246,234,222),mut=(206,186,170),acc=(214,112,70),gold=(205,170,115),card=(255,255,255,18),btn=(168,82,48),dark=True),
 'terra':dict(bg=(176,84,48),glow=(214,121,78),ink=(255,246,236),mut=(250,222,200),acc=(58,28,18),gold=(255,226,185),card=(255,255,255,30),btn=(58,28,18),dark=True),
 'crema':dict(bg=(248,239,229),glow=(255,250,244),ink=(58,32,22),mut=(120,88,72),acc=(184,88,52),gold=(170,128,70),card=(255,255,255,170),btn=(176,84,48),dark=False),
 'rosa':dict(bg=(236,200,192),glow=(248,224,216),ink=(72,32,30),mut=(122,76,70),acc=(170,70,52),gold=(150,100,60),card=(255,255,255,150),btn=(150,60,46),dark=False),
 'morado':dict(bg=(54,24,82),glow=(112,62,146),ink=(252,242,236),mut=(218,196,226),acc=(244,172,132),gold=(236,200,146),card=(255,255,255,24),btn=(176,86,56),dark=True),
 'malva':dict(bg=(232,218,240),glow=(248,240,252),ink=(60,30,72),mut=(118,88,130),acc=(176,84,52),gold=(150,104,70),card=(255,255,255,170),btn=(150,64,48),dark=False),
 'vino':dict(bg=(62,17,31),glow=(116,42,58),ink=(252,238,228),mut=(228,196,184),acc=(236,150,108),gold=(228,190,130),card=(255,255,255,20),btn=(190,92,64),dark=True),
}
def bg(W,H,p,seed=1):
    P=PAL[p];yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
    cx,cy=W*0.5,H*0.42;d=np.sqrt(((xx-cx)/(W*0.75))**2+((yy-cy)/(H*0.6))**2)
    t=np.clip(1-d,0,1)**1.6
    b=np.array(P['bg'],np.float32);g=np.array(P['glow'],np.float32)
    a=b[None,None,:]*(1-t[...,None])+g[None,None,:]*t[...,None]
    im=Image.fromarray(np.clip(a,0,255).astype(np.uint8)).convert('RGBA')
    r=random.Random(seed);d=ImageDraw.Draw(im,'RGBA')
    for _ in range(26):
        x,y=r.randint(0,W),r.randint(0,H);s=r.choice([1,2,2,3])
        d.ellipse((x-s,y-s,x+s,y+s),fill=(*P['acc'],r.randint(25,70)))
    return im
# logo
_src=Image.open('/home/claude/fem/assets/cierre_FemCare_1080x1920.png').convert('RGB').crop((215,265,865,690))
_a=np.asarray(_src).astype(np.float32).max(axis=2)
_m=np.clip((_a-100)/55,0,1)
LOGO_A=Image.fromarray((_m*255).astype(np.uint8))
def logo(p,width):
    P=PAL[p];w,h=LOGO_A.size
    L=Image.new('RGBA',(w,h),(0,0,0,0));ink=P['ink'] if P['dark'] else P['ink']
    col=Image.new('RGBA',(w,h),(*P['acc'],255))
    # zona "Fem Care" (y 205..335 en el recorte) con color de tinta
    d=ImageDraw.Draw(col);d.rectangle((0,205,w,335),fill=(*P['ink'],255))
    if p=='terra':
        col=Image.new('RGBA',(w,h),(*P['ink'],255))
    L=Image.composite(col,L,LOGO_A)
    return L.resize((width,int(h*width/w)),Image.LANCZOS)
def tw(d,s,f,sp=0): return sum(d.textlength(c,font=f)+sp for c in s)-sp if sp else d.textlength(s,font=f)
def T(im,xy,s,f,col,anchor='ma',sp=0):
    d=ImageDraw.Draw(im,'RGBA');x,y=xy
    if sp:
        w=tw(d,s,f,sp);x0=x-w/2 if anchor[0]=='m' else x
        for c in s:
            d.text((x0,y),c,font=f,fill=col,anchor='l'+anchor[1]);x0+=d.textlength(c,font=f)+sp
    else:d.text((x,y),s,font=f,fill=col,anchor=anchor)
def wrap(s,f,maxw):
    d=ImageDraw.Draw(Image.new('RGB',(4,4)));out=[];cur=''
    for w in s.split():
        t=(cur+' '+w).strip()
        if d.textlength(t,font=f)<=maxw:cur=t
        else:out.append(cur);cur=w
    out.append(cur);return out
def rrect(im,box,r,fill):
    L=Image.new('RGBA',im.size,(0,0,0,0));ImageDraw.Draw(L).rounded_rectangle(box,r,fill=fill);im.alpha_composite(L)
def heart_line(im,cx,cy,s,col,wd=5):
    pts=[]
    for i in range(0,361,3):
        t=math.radians(i);x=16*math.sin(t)**3;y=-(13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t))
        pts.append((cx+x*s,cy+y*s))
    ImageDraw.Draw(im,'RGBA').line(pts,fill=col,width=wd,joint='curve')
def button(im,cx,cy,w,h,s,P):
    rrect(im,(cx-w//2,cy-h//2,cx+w//2,cy+h//2),h//2,(*P['btn'],255));T(im,(cx,cy),s,PO(int(h*0.36),'Bold'),(255,240,228),'mm',sp=2)
def check(im,cx,cy,r,P):
    d=ImageDraw.Draw(im,'RGBA');d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=(*P['acc'],255))
    s=r*0.45;c=(255,246,236) if p_dark(P) else (255,255,255)
    d.line((cx-s,cy,cx-s*0.2,cy+s*0.8),fill=c,width=max(4,int(r*0.16)));d.line((cx-s*0.2,cy+s*0.8,cx+s,cy-s*0.7),fill=c,width=max(4,int(r*0.16)))
def p_dark(P):return P['dark']
HANDLE='@femcareintegral'
def closing(W,H,compact=False):
    """Cierre fijo: siempre cámara chocolate."""
    P=PAL['choco'];im=bg(W,H,'choco',seed=7)
    k=1.0 if H>=1800 else 0.84
    lw=int(560*k);lg=logo('choco',lw);y0=int(H*(0.12 if H>=1800 else 0.07))
    im.alpha_composite(lg,((W-lw)//2,y0));y=y0+lg.size[1]+int(56*k)
    T(im,(W//2,y),'Cuidamos de ti,',LO(int(52*k),True),P['ink'],'ma')
    T(im,(W//2,y+int(66*k)),'por dentro y por fuera',LO(int(52*k),True),P['acc'],'ma');y+=int(160*k)
    T(im,(W//2,y),'Dra. Karen María Reyes',LO(int(52*k),False,600),P['ink'],'ma');y+=int(72*k)
    T(im,(W//2,y),'GINECOLOGÍA  ·  ESTÉTICA',PO(int(28*k),'Medium'),P['gold'],'ma',sp=int(5*k));y+=int(84*k)
    button(im,W//2,y+int(40*k),int(620*k),int(112*k),'AGENDA TU CITA',P);y+=int(150*k)
    T(im,(W//2,y),'Llamadas o WhatsApp',PO(int(30*k),'Medium'),P['mut'],'ma');y+=int(48*k)
    T(im,(W//2,y),'5923-0574',PO(int(76*k),'Bold'),P['ink'],'ma');y+=int(92*k)
    T(im,(W//2,y),'3031-4296',PO(int(76*k),'Bold'),P['ink'],'ma');y+=int(104*k)
    ImageDraw.Draw(im).line((W//2-int(120*k),y,W//2+int(120*k),y),fill=P['gold'],width=2);y+=int(30*k)
    T(im,(W//2,y),'Hospital La Paz  ·  Clínica 609',PO(int(34*k),'Regular'),P['ink'],'ma');y+=int(50*k)
    T(im,(W//2,y),'Km. 22.5 Carretera a El Salvador',PO(int(30*k),'Light'),P['mut'],'ma');y+=int(60*k)
    T(im,(W//2,y),'Instagram  '+HANDLE,PO(int(32*k),'Medium'),P['gold'],'ma')
    return im.convert('RGB')

# ---------- carrusel ----------
CW,CH=1080,1350
def foot(im,P,n=None,tot=None):
    T(im,(CW//2,CH-62),'FEM CARE INTEGRAL  ·  '+HANDLE.upper(),PO(22,'Medium'),P['mut'],'mm',sp=3)
def cover(p,kick,title,sub,seed=1):
    P=PAL[p];im=bg(CW,CH,p,seed);lg=logo(p,300);im.alpha_composite(lg,((CW-300)//2,70))
    heart_line(im,CW//2,880,19,(*P['gold'],45),4)
    T(im,(CW//2,400),kick,PO(28,'Medium'),P['gold'],'ma',sp=6)
    f=LO(104,False,700);ls=[]
    for t in title:ls+=wrap(t,f,900)
    y=480
    for i,l in enumerate(ls):
        T(im,(CW//2,y),l,f,P['ink'] if i<len(ls)-1 or len(ls)==1 else P['acc'],'ma');y+=128
    y+=24
    for l in wrap(sub,LO(40,True),820):
        T(im,(CW//2,y),l,LO(40,True),P['mut'],'ma');y+=58
    rrect(im,(CW//2-190,CH-190,CW//2+190,CH-110),40,(*P['btn'],255));T(im,(CW//2-22,CH-150),'DESLIZA',PO(28,'Bold'),(255,240,228),'mm',sp=4);ax=CW//2+78;d_=ImageDraw.Draw(im);d_.line((ax,CH-150,ax+34,CH-150),fill=(255,240,228),width=4);d_.line((ax+22,CH-162,ax+34,CH-150),fill=(255,240,228),width=4);d_.line((ax+22,CH-138,ax+34,CH-150),fill=(255,240,228),width=4)
    return im.convert('RGB')
def textslide(p,n,tot,head,body,seed=2,big=None):
    P=PAL[p];im=bg(CW,CH,p,seed)
    T(im,(110,110),f'{n:02d}',LO(120,False,700),(*P['acc'],255),'la');T(im,(CW-110,150),f'{n}/{tot}',PO(24,'Medium'),P['mut'],'ra')
    ImageDraw.Draw(im).line((110,262,230,262),fill=P['gold'],width=4)
    f=LO(76,False,700);y=320
    for l in wrap(head,f,860):T(im,(110,y),l,f,P['ink'],'la');y+=96
    y+=30
    heart_line(im,CW-200,CH-250,9,(*P['acc'],80),4)
    for l in wrap(body,PO(46),860):T(im,(110,y),l,PO(46),P['ink'],'la');y+=72
    foot(im,P);return im.convert('RGB')
def listslide(p,n,tot,head,items,sub=None,seed=3):
    P=PAL[p];im=bg(CW,CH,p,seed)
    T(im,(110,110),f'{n:02d}',LO(120,False,700),(*P['acc'],255),'la');T(im,(CW-110,150),f'{n}/{tot}',PO(24,'Medium'),P['mut'],'ra')
    ImageDraw.Draw(im).line((110,262,230,262),fill=P['gold'],width=4)
    f=LO(70,False,700);y=310
    for l in wrap(head,f,860):T(im,(110,y),l,f,P['ink'],'la');y+=88
    y+=24
    if sub:
        for l in wrap(sub,PO(32),860):T(im,(110,y),l,PO(32),P['mut'],'la');y+=48
        y+=14
    n_=len(items);avail=CH-130-y;h=min(150,(avail-(n_-1)*20)//n_)
    for i,it in enumerate(items):
        yy=y+i*(h+20);rrect(im,(100,yy,CW-100,yy+h),34,P['card']);check(im,160,yy+h//2,28,P)
        ls=wrap(it,PO(36,'Medium'),700);fs=PO(36,'Medium') if len(ls)<=2 else PO(32,'Medium')
        ty=yy+h//2-(len(ls)-1)*24
        for j,l in enumerate(ls):T(im,(214,ty+j*48),l,fs,P['ink'],'lm')
    foot(im,P);return im.convert('RGB')
def splitslide(p,n,tot,head,left,right,seed=4):
    P=PAL[p];im=bg(CW,CH,p,seed)
    T(im,(110,110),f'{n:02d}',LO(120,False,700),(*P['acc'],255),'la');T(im,(CW-110,150),f'{n}/{tot}',PO(24,'Medium'),P['mut'],'ra')
    ImageDraw.Draw(im).line((110,262,230,262),fill=P['gold'],width=4)
    f=LO(70,False,700);y=310
    for l in wrap(head,f,860):T(im,(110,y),l,f,P['ink'],'la');y+=88
    y+=30
    yy=y
    for k,(ttl,pts,col) in enumerate([left,right]):
        rows=[wrap(pt,PO(40),780) for pt in pts];nl=sum(len(r) for r in rows)
        hh=110+nl*58+len(pts)*18;rrect(im,(100,yy,CW-100,yy+hh),36,P['card'])
        T(im,(150,yy+38),ttl,PO(36,'Bold'),P['acc'] if k==0 else P['gold'],'la',sp=2);ty=yy+110
        for r in rows:
            ImageDraw.Draw(im).ellipse((152,ty+24,168,ty+40),fill=P['acc'])
            for l in r:T(im,(196,ty+32),l,PO(40),P['ink'],'lm');ty+=58
            ty+=18
        yy+=hh+30
    foot(im,P);return im.convert('RGB')
def statslide(p,n,tot,kick,big,unit,body,seed=5):
    P=PAL[p];im=bg(CW,CH,p,seed)
    T(im,(110,110),f'{n:02d}',LO(120,False,700),(*P['acc'],255),'la');T(im,(CW-110,150),f'{n}/{tot}',PO(24,'Medium'),P['mut'],'ra')
    T(im,(CW//2,430),kick,PO(30,'Medium'),P['gold'],'ma',sp=5)
    T(im,(CW//2,500),big,LO(260,False,700),P['acc'],'ma');T(im,(CW//2,800),unit,LO(54,True),P['ink'],'ma')
    y=930
    for l in wrap(body,PO(38),840):T(im,(CW//2,y),l,PO(38),P['ink'],'ma');y+=58
    foot(im,P);return im.convert('RGB')
def build(out,slides):
    import os;os.makedirs(out,exist_ok=True)
    for i,s in enumerate(slides,1):s.save(f'{out}/{i:02d}.jpg',quality=93,subsampling=0)
    sh=Image.new('RGB',(270*len(slides),338),(30,30,30))
    for i,s in enumerate(slides):sh.paste(s.resize((270,338)),(i*270,0))
    sh.save(out+'/sheet.png')
