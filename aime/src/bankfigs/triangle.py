# 相似與追角那一組（題號 110–114）的附圖。座標都由題目條件算出。
def canvas(x0,x1,y0,y1,sc,pad=26):
    v=V(sc,pad-x0*sc,pad+y1*sc)
    return v,round((x1-x0)*sc+2*pad),round((y1-y0)*sc+2*pad)
def poly(v,pts,fill,op=0.16):
    s=" ".join("%.1f,%.1f"%v.p(p) for p in pts)
    v.b+=f'<polygon points="{s}" fill="{fill}" fill-opacity="{op}" stroke="none"/>'
def add(a,b,t=1):return (a[0]+t*b[0],a[1]+t*b[1])
def sub(a,b):return (a[0]-b[0],a[1]-b[1])
def lerp(a,b,t):return add(a,sub(b,a),t)
def unit(a):
    l=math.hypot(*a);return (a[0]/l,a[1]/l)
def mark(v,P,A,B,t,r,tr,c=R):
    "角的弧線和標籤；r 弧半徑、tr 字離頂點的距離（畫布像素）"
    u,w=unit(sub(A,P)),unit(sub(B,P));p=v.p(P)
    a=(p[0]+r*u[0],p[1]-r*u[1]);b=(p[0]+r*w[0],p[1]-r*w[1])
    sw=0 if (u[0]*w[1]-u[1]*w[0])>0 else 1
    v.b+=f'<path d="M{a[0]:.1f},{a[1]:.1f} A{r},{r} 0 0 {sw} {b[0]:.1f},{b[1]:.1f}" fill="none" stroke="{c}" stroke-width="1.4"/>'
    m=unit(add(u,w))
    v.b+=f'<text x="{p[0]+tr*m[0]:.1f}" y="{p[1]-tr*m[1]+5:.1f}" text-anchor="middle" fill="{c}" stroke="none">{t}</text>'

# ── 110
th=math.pi/7;x=(math.pi-th)/2;leg=10
A=(0,leg*math.cos(th/2));B=(-leg*math.sin(th/2),0);Cc=(-B[0],0)
bc=2*Cc[0];uAB,uAC=unit(sub(B,A)),unit(sub(Cc,A))
E=add(A,uAB,bc);D=add(A,uAC,2*bc*math.cos(th))
CHK+=[abs(math.dist(E,D)-bc)<1e-9,abs(math.dist(D,B)-bc)<1e-9]
v,w,h=canvas(B[0],Cc[0],0,A[1],44,34)
v.L(A,B);v.L(B,Cc);v.L(Cc,A);v.L(E,D,G,2);v.L(D,B,G,2);v.L(A,E,G,2);v.L(B,Cc,G,2)
mark(v,A,B,Cc,"θ",30,46);mark(v,E,D,B,"2θ",15,30);mark(v,B,E,D,"2θ",30,47);mark(v,Cc,B,A,"x",20,34);mark(v,D,B,Cc,"x",22,36)
for p,t,dx,dy in((A,"A",-5,-9),(B,"B",-17,8),(Cc,"C",8,8),(D,"D",9,2),(E,"E",-18,0)):v.D(p,t,dx,dy)
F['n110']=svg(w,h,v.b,"四條綠色線段一樣長。","等腰三角形裡的折線")

# ── 111：三邊 200、240、300
s=80.0;p,q,r_=200,240,300
Q1,R1=(0,0),(p,0)                    # 長 200 的邊
px=(r_*r_-q*q+p*p)/(2*p);P1=(px,math.sqrt(r_*r_-px*px))   # |P1Q1|=300, |P1R1|=240
def corner(V_,U,W,opp):
    k=s/opp;return lerp(V_,U,k),lerp(V_,W,k)
pa,pb=corner(P1,Q1,R1,p);qa,qb=corner(Q1,R1,P1,q);ra,rb=corner(R1,P1,Q1,r_)
hexa=[pb,pa,qb,qa,rb,ra]
CHK+=[abs(math.dist(hexa[i],hexa[(i+1)%6])-s)<1e-9 for i in range(6)]
CHK+=[abs(math.dist(P1,Q1)-300)<1e-9,abs(math.dist(P1,R1)-240)<1e-9]
v,w,h=canvas(0,p,0,P1[1],1.35,58)
poly(v,hexa,G,0.18)
for a_,b_ in((P1,Q1),(Q1,R1),(R1,P1)):v.L(a_,b_)
for a_,b_ in((pa,pb),(qa,qb),(ra,rb)):v.L(a_,b_,G,2.2)
for a_,b_ in((qb,pa),(rb,qa),(pb,ra)):v.L(a_,b_,G,2.2)
for a_,b_ in((pa,pb),(qa,qb),(ra,rb),(pa,qb),(qa,rb),(ra,pb)):v.D(a_,c=G);v.D(b_,c=G)
cen=((pa[0]+pb[0]+qa[0]+qb[0]+ra[0]+rb[0])/6,(pa[1]+pb[1]+qa[1]+qb[1]+ra[1]+rb[1])/6)
for a_,b_ in((pa,pb),(qa,qb),(ra,rb),(pa,qb),(qa,rb),(ra,pb)):
    m=lerp(a_,b_,0.5)
    if abs(m[1])<1e-9:continue
    u=unit(sub(cen,m));v.T(m,"s",u[0]*12-4,-u[1]*12+5,G)
v.T(lerp(Q1,qa,0.5),"200s/240",-30,18,R);v.T(lerp(R1,rb,0.5),"200s/300",-30,18,R)
v.T(lerp(Q1,R1,0.5),"s",-4,18,R)
v.T(lerp(P1,Q1,0.5),"300",-36,-6);v.T(lerp(P1,R1,0.5),"240",8,-6)
h+=14
F['n111']=svg(w+30,h,f'<g transform="translate(20,0)">{v.b}</g>',"底邊長 200，紅字是它被切成的三段：左角用掉 200s/240，中間是 s，右角用掉 200s/300。","大三角形切掉三個角")

# ── 112
KN=math.sqrt(98**2+65**2);K,N=(0,0),(KN,0);M=(98*98/KN,98*65/KN)
kp=28*28/KN;L=(kp,math.sqrt(28**2-kp**2));P=(kp,0);O=(kp,kp*M[1]/M[0])
CHK+=[abs(math.dist(K,L)-28)<1e-9,abs(math.dist(M,N)-65)<1e-9,abs(math.dist(K,O)-8)<1e-9,
      abs((K[0]-L[0])*(N[0]-L[0])+(K[1]-L[1])*(N[1]-L[1]))<1e-6]
v,w,h=canvas(0,KN,0,M[1],3.1,30)
v.L(K,L);v.L(L,M);v.L(M,N);v.L(N,K);v.L(K,M,G,1.8);v.L(L,N,G,1.8);v.L(L,P,R,1.8,"5 4")
v.R_(P,L,N,6);v.R_(M,K,N);v.R_(L,K,N)
for p_,t,dx,dy in((K,"K",-18,6),(L,"L",-8,-9),(M,"M",0,-10),(N,"N",8,6),(O,"O",-15,-3),(P,"P",-3,19)):v.D(p_,t,dx,dy)
v.T(lerp(K,L,0.6),"28",-22,0);v.T(lerp(M,N,0.5),"65",6,-4)
F['n112']=svg(w,h,v.b,"紅色虛線過 L 垂直 KN，垂足是 P，和 KM 交於 O。","有兩個直角的四邊形")

# ── 113
B,Cc=(0,0),(220,0);ax=(120**2+220**2-180**2)/440;A=(ax,math.sqrt(120**2-ax*ax))
U,V_=lerp(A,B,0.25),lerp(A,Cc,0.25)                # ℓA
b1,b2=lerp(B,Cc,0.25),lerp(B,A,0.25)               # ℓB
c1,c2=lerp(Cc,B,0.125),lerp(Cc,A,0.125)            # ℓC
P3=(U[0]+55-165,U[1]);P2=(U[0]+192.5,U[1])
def meet(a,b,c,d):
    r=sub(b,a);s_=sub(d,c);t=((c[0]-a[0])*s_[1]-(c[1]-a[1])*s_[0])/(r[0]*s_[1]-r[1]*s_[0]);return add(a,r,t)
P1=meet(b1,b2,c1,c2)
CHK+=[abs(math.dist(U,V_)-55)<1e-9,abs(math.dist(b1,b2)-45)<1e-9,abs(math.dist(c1,c2)-15)<1e-9,
      math.dist(meet(U,V_,b1,b2),P3)<1e-9,math.dist(meet(U,V_,c1,c2),P2)<1e-9]
v,w,h=canvas(P3[0],P2[0],P1[1],A[1],1.2,30)
v.L(A,B);v.L(B,Cc);v.L(Cc,A)
v.L(P3,P2,G,1.4);v.L(P3,P1,G,1.4);v.L(P1,P2,G,1.4)
v.L(U,V_,R,3.2);v.L(b1,b2,R,3.2);v.L(c1,c2,R,3.2)
for p_,t,dx,dy in((A,"A",-5,-9),(B,"B",-17,12),(Cc,"C",6,15),(U,"U",-16,-6),(V_,"V",5,-6),(P1,"X",-5,20),(P2,"Y",6,-6),(P3,"Z",-16,-6)):v.D(p_,t,dx,dy)
v.T(lerp(U,V_,0.5),"55",-8,-6,R);v.T(lerp(b1,b2,0.5),"45",7,-1,R);v.T(c1,"15",-22,-4,R)
v.T(lerp(P3,P2,0.93),"ℓ<tspan font-size=\"11\" dy=\"3\">A</tspan>",-5,-8,G)
v.T(lerp(P1,P3,0.35),"ℓ<tspan font-size=\"11\" dy=\"3\">B</tspan>",-18,12,G)
v.T(lerp(P1,P2,0.35),"ℓ<tspan font-size=\"11\" dy=\"3\">C</tspan>",8,10,G)
F['n113']=svg(w,h,v.b,"紅色是三條直線在 △ABC 內部的部分，三條直線圍成 △XYZ。","三條平行線圍成的大三角形")

# ── 114：用 4 塊示意
B,Cc=(0,0),(5*math.sqrt(3),0);ax=(81+75-144)/(10*math.sqrt(3));A=(ax,math.sqrt(81-ax*ax))
CHK+=[abs(math.dist(A,B)-9)<1e-9,abs(math.dist(A,Cc)-12)<1e-9]
v,w,h=canvas(0,Cc[0],0,A[1],34,34)
v.L(A,B);v.L(B,Cc);v.L(Cc,A)
for k in (1,2,3):
    t=math.sqrt(k/4);P_,Q_=lerp(A,B,t),lerp(A,Cc,t);v.L(P_,Q_,G,1.8)
    v.D(P_,f'P<tspan font-size="11" dy="3">{k}</tspan>',-24,4);v.D(Q_,f'Q<tspan font-size="11" dy="3">{k}</tspan>',9,0)
for p_,t,dx,dy in((A,"A",-5,-9),(B,"B",-17,12),(Cc,"C",8,12)):v.D(p_,t,dx,dy)
F['n114']=svg(w,h,v.b,"只畫 4 塊的情形：四塊面積相等，越往下的梯形越扁。","平行線把三角形分成等面積")
