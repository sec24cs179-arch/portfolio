import sys,math,os,subprocess
import numpy as np
from PIL import Image,ImageDraw,ImageFont
W,H,FPS=1920,1080,24
D='/usr/share/fonts/truetype/liberation/'
fonts={}
def F(s,b=True,m=False):
    k=(s,b,m)
    if k not in fonts:fonts[k]=ImageFont.truetype(D+('LiberationMono-Regular.ttf' if m else 'LiberationSans-Bold.ttf' if b else 'LiberationSans-Regular.ttf'),s)
    return fonts[k]
CY=(34,211,238);BL=(59,130,246);PU=(139,92,246);WH=(240,246,255);RD=(248,113,113);GR=(52,211,153);MU=(148,163,184);OR=(251,146,60);NV=(14,28,62)
yy,xx=np.mgrid[0:H,0:W];tt=yy/H
base=np.array((5,10,28))+(np.array((10,24,56))-np.array((5,10,28)))*tt[...,None]
def gl(cx,cy,r,col,k):
    dd=np.sqrt((xx-cx)**2+(yy-cy)**2)/r;return np.clip(1-dd,0,1)[...,None]**2*np.array(col)*k
base=base+gl(1600,150,900,CY,.18)+gl(250,950,900,PU,.22)+gl(960,540,1100,BL,.07)
base[::60,:]+=5;base[:,::60]+=5
BG=Image.fromarray(np.clip(base,0,255).astype('uint8'))
def E(t):t=max(0,min(1,t));return 1-(1-t)**3
def A(a):return int(255*max(0,min(1,a)))
def T(d,xy,s,font,col,a=1,anchor='mm'):d.text(xy,s,font=font,fill=(*col,A(a)),anchor=anchor)
def RB(d,box,r=26,fill=NV,line=CY,a=1,w=3):d.rounded_rectangle(box,r,fill=(*fill,A(a*.93)),outline=(*line,A(a)),width=w)
def GL(d,cx,cy,r,col,a):
    for i in range(7):
        rr=r*(1+i*.2);d.ellipse((cx-rr,cy-rr,cx+rr,cy+rr),fill=(*col,A(a*.05)))
def LN(d,p,q,col,a=1,w=4):d.line([p,q],fill=(*col,A(a)),width=w)
def PT(p,q,u):return (p[0]+(q[0]-p[0])*u,p[1]+(q[1]-p[1])*u)
def DOT(d,p,q,u,col,a=1,r=13):
    x,y=PT(p,q,u);GL(d,x,y,r,col,a);d.ellipse((x-r,y-r,x+r,y+r),fill=(*col,A(a)))
def node(d,c,w,h,title,sub,col,a,fill=NV,ts=40):
    RB(d,(c[0]-w/2,c[1]-h/2,c[0]+w/2,c[1]+h/2),fill=fill,line=col,a=a)
    if sub:
        T(d,(c[0],c[1]-14),title,F(ts),WH,a);T(d,(c[0],c[1]+30),sub,F(24,False,True),MU,a)
    else:T(d,c,title,F(ts),WH,a)
def mark(d,cx,cy,s,a):
    pts=[(cx-s*.55,cy+s*.4),(cx,cy-s*.6),(cx+s*.55,cy+s*.4)]
    GL(d,cx,cy,s*.9,CY,a)
    for i in range(3):LN(d,pts[i],pts[(i+1)%3],(CY,BL,PU)[i],a,max(4,int(s*.07)))
    for p,c in zip(pts,(CY,BL,PU)):d.ellipse((p[0]-s*.16,p[1]-s*.16,p[0]+s*.16,p[1]+s*.16),fill=(*c,A(a)))
    d.ellipse((cx-s*.2,cy-s*.2,cx+s*.2,cy+s*.2),fill=(*WH,A(a)))
def head(d,lab,txt,a):
    T(d,(960,95),lab,F(26,False,True),CY,a);T(d,(960,160),txt,F(68),WH,a)
def arrow(d,p,q,col,a=1,w=5):
    LN(d,p,q,col,a,w);ang=math.atan2(q[1]-p[1],q[0]-p[0])
    for s in (2.6,-2.6):d.line([q,(q[0]-30*math.cos(ang+s*.18*1),q[1]-30*math.sin(ang+s*.18))],fill=(*col,A(a)),width=w)
CL=(280,560);GW=(960,560);PV=[(1650,340),(1650,560),(1650,780)];PN=['OpenAI','Google Gemini','Anthropic Claude']
def s1(d,t,m):
    a=E(t/1.0)*m;mark(d,960,420,150*(.7+.3*E(t/1.4)),a)
    f=F(160);w1=d.textlength('Nexus',font=f);w2=d.textlength('AI',font=f);x0=960-(w1+w2)/2;al=E((t-.9)/1.0)*m
    T(d,(x0,690),'Nexus',f,WH,al,'lm');T(d,(x0+w1,690),'AI',f,CY,al,'lm')
    T(d,(960,820),'MULTI-MODEL AI WORKSPACE',F(34,False,True),MU,E((t-2.2)/1.0)*m)
def s2(d,t,m):
    head(d,'01 / THE PROBLEM','Every AI provider is its own integration.',m)
    node(d,(330,560),360,180,'Your app','',BL,E(t/.6)*m)
    for i,(p,n) in enumerate(zip(PV,PN)):
        q=(p[0]-60,p[1]);u=E((t-.5-i*.4)/.8)
        node(d,(1580,p[1]),400,130,n,'own SDK · limits · outages',RD if t>4 else BL,u*m,ts=36)
        for k,ph in enumerate((0,2)):
            pts=[]
            for j in range(41):
                v=j/40;px=510+(1380-510)*v;py=560+(p[1]-560)*v+math.sin(v*9+ph+t*3+i)*26*math.sin(v*3.14)
                pts.append((px,py))
            n_=int(41*u);
            if n_>1:d.line(pts[:n_],fill=(*(OR if k else RD),A(.75*m)),width=4)
    T(d,(960,960),'Different keys. Different formats. Different failures.',F(40,False),MU,E((t-2)/1)*m)
def lines3(d,m,t,col=CY):
    LN(d,(CL[0]+170,CL[1]),(GW[0]-210,GW[1]),col,.8*m,5)
    for p in PV:LN(d,(GW[0]+210,GW[1]),(p[0]-190,p[1]),col,.8*m,5)
def s3(d,t,m):
    head(d,'02 / THE SOLUTION','One gateway. Every model.',m)
    u=E((t-.4)/.9);node(d,CL,320,150,'Client','React workspace',BL,E(t/.6)*m)
    lines3(d,m*u,t);GL(d,GW[0],GW[1],150,CY,.8*u*m)
    node(d,GW,420,230,'LLM Gateway','single entry point',CY,u*m,ts=48)
    for p,n in zip(PV,PN):node(d,p,360,110,n,'',PU,u*m,ts=34)
    for i in range(3):
        v=(t*.5+i/3)%1
        if t>1.5:DOT(d,(CL[0]+170,CL[1]),(GW[0]-210,GW[1]),v,CY,m);
        if t>1.5:DOT(d,(GW[0]+210,GW[1]),(PV[i][0]-190,PV[i][1]),v,PU,m)
def s4(d,t,m):
    head(d,'03 / RESILIENT ROUTING','Fallback and circuit breaker.',m)
    node(d,CL,320,150,'Client','',BL,m);GL(d,GW[0],GW[1],130,CY,.7*m)
    node(d,GW,420,230,'LLM Gateway','',CY,m,ts=48)
    lines3(d,m,t)
    bad=2.5<=t<6.5
    cols=[(RD if t>=2.5 else PU),GR if t>=4.5 else PU,PU]
    labs=['OpenAI','Google Gemini','Anthropic Claude']
    for i,p in enumerate(PV):
        sub='UNAVAILABLE' if (i==0 and t>=2.5) else ('OK' if (i==1 and t>=5.6) else '')
        node(d,p,360,110,labs[i],sub,cols[i],m,ts=34)
    if t<2.5:
        u=E(t/1.2);DOT(d,(CL[0]+170,CL[1]),(GW[0]-210,GW[1]),min(1,t/.9),CY,m)
        if t>.9:DOT(d,(GW[0]+210,GW[1]),(PV[0][0]-190,PV[0][1]),min(1,(t-.9)/1.2),CY,m)
    elif t>=4:
        v=E((t-4)/1.5);DOT(d,(GW[0]+210,GW[1]),(PV[1][0]-190,PV[1][1]),v,GR,m)
    if t>=2.8:
        RB(d,(GW[0]-170,GW[1]+150,GW[0]+170,GW[1]+215),r=30,fill=(60,20,28) if t<6.5 else NV,line=RD if t<6.5 else GR,a=E((t-2.8)/.5)*m)
        T(d,(GW[0],GW[1]+183),'CIRCUIT: OPEN' if t<6.5 else 'RECOVERED',F(32,True,True),RD if t<6.5 else GR,E((t-2.8)/.5)*m)
    cap='Intelligent routing picks a provider' if t<2.5 else 'Provider fails → circuit breaker opens' if t<4 else 'Fallback routes the request to the next provider'
    T(d,(960,960),cap,F(44,False),WH,m)
def s5(d,t,m):
    head(d,'04 / THE WORKSPACE','Three tools. One place.',m)
    items=[('AI Chat','Talk to OpenAI, Gemini and Claude from one workspace.'),('Knowledge Hub','Organise the knowledge your AI works with.'),('Prompt Studio','Create and manage your prompts.')]
    for i,(ti,de) in enumerate(items):
        c=(360+i*600,590);u=E((t-.4-i*3.1)/.8)*m;oy=(1-u)*40
        RB(d,(c[0]-250,c[1]-230+oy,c[0]+250,c[1]+230+oy),fill=NV,line=(CY,BL,PU)[i],a=u)
        cx,cy=c[0],c[1]-90+oy;col=(CY,BL,PU)[i];GL(d,cx,cy,70,col,u)
        if i==0:
            RB(d,(cx-70,cy-50,cx+70,cy+40),r=22,fill=NV,line=col,a=u);d.polygon([(cx-30,cy+40),(cx-50,cy+75),(cx-5,cy+40)],fill=(*col,A(u)))
            for k in (-30,0,30):d.ellipse((cx+k-8,cy-14,cx+k+8,cy+2),fill=(*WH,A(u)))
        elif i==1:
            for k in range(3):RB(d,(cx-70,cy-55+k*38,cx+70,cy-25+k*38),r=10,fill=NV,line=col,a=u,w=4)
        else:T(d,(cx,cy),'{ }',F(110,True,True),col,u)
        T(d,(c[0],c[1]+50+oy),ti,F(50),WH,u)
        words=de.split();ln=[];s='';
        for w in words:
            if len(s+w)>26:ln.append(s);s=''
            s+=w+' '
        ln.append(s)
        for k,l in enumerate(ln):T(d,(c[0],c[1]+120+oy+k*40),l.strip(),F(30,False),MU,u)
def s6(d,t,m):
    head(d,'05 / ARCHITECTURE','Built on a modern stack.',m)
    u=E((t-6.2)/.8)*m
    d.rounded_rectangle((60,330,1500,800),30,outline=(*BL,A(u*.9)),width=4)
    T(d,(130,360),'Docker',F(30,True,True),BL,u,'lm')
    spec=[((270,575),'React','TypeScript',CY,.4),((770,575),'FastAPI','Python',BL,1.7),((1260,440),'PostgreSQL','',PU,3.0),((1260,690),'Redis','',PU,4.2)]
    for c,ti,sub,col,t0 in spec:
        node(d,c,330 if c[0]<1000 else 320,170 if c[0]<1000 else 120,ti,sub,col,E((t-t0)/.7)*m,ts=46)
    arrow(d,(440,575),(590,575),CY,E((t-1.2)/.5)*m);arrow(d,(945,555),(1095,455),BL,E((t-2.6)/.5)*m);arrow(d,(945,595),(1095,680),BL,E((t-3.8)/.5)*m)
    node(d,(1730,575),300,360,'LLM','OpenAI · Gemini · Claude',GR,E((t-5)/.7)*m,ts=46)
    arrow(d,(945,575),(1575,575),GR,E((t-5.2)/.6)*.0)
SHOT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'nexus_dashboard.png')
def s7(d,t,m,im):
    head(d,'06 / INSIDE NEXUSAI','Control, visibility and access.',m)
    if os.path.exists(SHOT):
        s=Image.open(SHOT).convert('RGB');k=1+.05*E(t/10);w=int(1500*k);h=int(s.height*w/s.width);s=s.resize((w,h))
        box=(960-750,250);RB(d,(box[0]-14,box[1]-14,box[0]+1514,box[1]+780),r=22,line=CY,a=m)
        im.paste(s.crop((0,0,1500,min(h,766))),box);return
    rows=[('Usage analytics','See how the workspace is used.',CY),('Role-based access control','Decide who can use what.',BL),('Provider routing','Fallback and circuit breaker protection.',PU)]
    for i,(a_,b_,c_) in enumerate(rows):
        u=E((t-.6-i*1.6)/.8)*m;ox=(1-u)*120
        RB(d,(300+ox,290+i*210,1620+ox,460+i*210),fill=NV,line=c_,a=u)
        T(d,(380+ox,350+i*210),a_,F(54),WH,u,'lm');T(d,(380+ox,415+i*210),b_,F(32,False),MU,u,'lm')
def s8(d,t,m):
    a=E(t/.9)*m;mark(d,960,340,120,a)
    f=F(150);w1=d.textlength('Nexus',font=f);w2=d.textlength('AI',font=f);x0=960-(w1+w2)/2
    T(d,(x0,590),'Nexus',f,WH,a,'lm');T(d,(x0+w1,590),'AI',f,CY,a,'lm')
    for i,w in enumerate(['One Workspace.','Multiple AI Models.','Intelligent Routing.']):
        T(d,(960,760+i*70),w,F(52,False),(CY,WH,PU)[i] if False else WH,E((t-1-i*1.0)/.8)*m)
SC=[(5,s1),(5,s2),(7,s3),(8,s4),(10,s5),(8,s6),(10,s7),(7,s8)]
def frame(i):
    sec=i/FPS;acc=0
    for dur,fn in SC:
        if sec<acc+dur or fn is SC[-1][1]:
            t=sec-acc;m=min(E(t/.45) if acc>0 else 1,E((dur-t)/.45) if fn is not SC[-1][1] else 1);break
        acc+=dur
    im=BG.copy();d=ImageDraw.Draw(im,'RGBA')
    y=(sec*140)%H;d.rectangle((0,y,W,y+3),fill=(*CY,12))
    fn(d,t,m) if fn is not s7 else fn(d,t,m,im)
    return im
if __name__=='__main__':
    a,b,out=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
    pr=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','30','-pix_fmt','yuv420p','-g','48',out],stdin=subprocess.PIPE)
    for i in range(a,b):pr.stdin.write(frame(i).tobytes())
    pr.stdin.close();pr.wait()
