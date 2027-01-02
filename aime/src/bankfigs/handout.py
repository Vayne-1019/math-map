# 第二堂課講義 18 題的分步附圖（詳解在 handout.txt）
def poly(v,pts,c,o=.18):  # 淡色填滿
    v.b+='<polygon points="'+" ".join(f"{x:.1f},{y:.1f}" for x,y in map(v.p,pts))+f'" fill="{c}" fill-opacity="{o}"/>'
def ang(v,P,A,B,r,c=R):  # 角弧
    a=v.p(P);u=v.p(A);w=v.p(B);k=lambda q:(a[0]+(q[0]-a[0])/math.dist(a,q)*r,a[1]+(q[1]-a[1])/math.dist(a,q)*r)
    p,q=k(u),k(w);s=1 if (p[0]-a[0])*(q[1]-a[1])-(p[1]-a[1])*(q[0]-a[0])>0 else 0
    v.b+=f'<path d="M{p[0]:.1f},{p[1]:.1f} A{r},{r} 0 0 {s} {q[0]:.1f},{q[1]:.1f}" fill="none" stroke="{c}" stroke-width="2"/>'
foot=lambda P,A,B:(lambda t:(A[0]+t*(B[0]-A[0]),A[1]+t*(B[1]-A[1])))(((P[0]-A[0])*(B[0]-A[0])+(P[1]-A[1])*(B[1]-A[1]))/math.dist(A,B)**2)

# 第 2 題：5 張椅子坐 3 人
b=""
for k,(pat,t) in enumerate((("10101","1，1，1"),("11010","2，1，0"),("01101","0，2，1"))):
    CHK+=[pat.count("1")==3,"，".join(str(len(g)) for g in pat.split("0"))==t]
    b+=chairs(pat,8+42*k)+f'<text x="222" y="{29+42*k}" fill="{R}">{t}</text>'
F['h2']=svg(290,130,b,"綠色是有人坐，沒塗色的是空椅。右邊紅字是左、中、右三個空隙各坐幾人。","五張椅子坐三人的三個例子")

# 第 4 題：選 4,5
b=""
for i in range(1,11):
    x=8+30*(i-1);on=i in(4,5);no=i in(3,6)
    b+=f'<rect x="{x}" y="10" width="28" height="30" rx="4" fill="{G if on else "var(--card)"}" stroke="{C}"/><text x="{x+14}" y="31" text-anchor="middle" fill="{"var(--card)" if on else R if no else C}">{i}</text>'
    if no:b+=f'<path d="M{x+3},13 L{x+25},37 M{x+25},13 L{x+3},37" stroke="{R}" stroke-width="1.6"/>'
b+=f'<path d="M8,48 v6 H66 v-6 M188,48 v6 H306 v-6" fill="none" stroke="{C}"/><text x="37" y="74" text-anchor="middle" font-size="14">左邊 2 個</text><text x="247" y="74" text-anchor="middle" font-size="14">右邊 4 個</text>'
F['h4']=svg(314,84,b,"綠色是選定的那一對，打叉的不能選。","選定 4 和 5 之後的十個數")

# 第 5 題：3 點、2 點的 8 個區域
As=[(0,4),(3.4,4),(6.6,4)];Bs=[(1.4,0),(5.6,0)];seg=[(a,q) for a in As for q in Bs]
side=lambda x,y:tuple(x>q[0]+(a[0]-q[0])*y/4 for a,q in seg)
cell={}
for i in range(-20,290):
    for j in range(1,80):
        x,y=i*.03,j*.05;cell.setdefault(side(x,y),[]).append((x,y))
reg=[c for s,c in cell.items() if any(s) and not all(s)]
CHK+=[len(reg)==8]
v=V(40,24,190);v.L((-.3,4),(7,4));v.L((-.3,0),(7,0))
for a,q in seg:v.L(a,q,C,1.4)
for i,a in enumerate(As):v.D(a,f"A{'₁₂₃'[i]}",-7,-9)
for i,q in enumerate(Bs):v.D(q,f"B{'₁₂'[i]}",-7,22)
cen=sorted(((sum(p[0] for p in c)/len(c),sum(p[1] for p in c)/len(c)) for c in reg),key=lambda p:(-round(p[1]),p[0]))
for i,p in enumerate(cen,1):v.T(p,str(i),-4,6,R)
F['h5']=svg(315,222,v.b,"紅字標出 8 個有界的區域。","上三點下兩點的八個區域")
# 新線段碰到 2 條舊線段
old=[((.6,4),(4.6,0)),((2.6,4),(6,0))];N=((5.6,4),(.8,0))
def cross(a,b):
    f=lambda s,y:s[1][0]+(s[0][0]-s[1][0])*y/4
    d0,d4=f(a,0)-f(b,0),f(a,4)-f(b,4);y=4*d0/(d0-d4);return (f(a,y),y)
cs=sorted((cross(N,o) for o in old),key=lambda p:p[1]);CHK+=[len(cs)==2,all(0<p[1]<4 for p in cs)]
v=V(40,24,178);v.L((-.3,4),(7,4));v.L((-.3,0),(7,0))
for o in old:v.L(*o)
v.L(*N,R,3)
for p in cs:v.D(p,c=R)
ps=[N[1]]+cs+[N[0]]
for i in range(3):
    m=((ps[i][0]+ps[i+1][0])/2,(ps[i][1]+ps[i+1][1])/2);v.T(m,str(i+1),-16,-3,R)
F['h5b']=svg(315,195,v.b,"紅線是新加的線段，被兩個交點切成 1、2、3 三小段。","新線段被切成三段")

# 第 6 題：兩個相似三角形
s5=math.sqrt(500);A=(0,0);B=(s5,0);Cc=(0,s5);px=400/(2*s5);P=(px,math.sqrt(100-px*px))
CHK+=[abs(math.dist(P,B)-10*math.sqrt(2))<1e-9,abs(math.dist(P,Cc)-20)<1e-9]
v=V(5.6,18,150);d=29.5;sh=lambda p:(p[0]+d,p[1])
for f,T3,c in((lambda p:p,(A,P,B),G),(sh,(B,P,Cc),R)):
    poly(v,[f(p) for p in T3],c)
    for a,q in((A,B),(B,Cc),(Cc,A),(A,P),(B,P),(Cc,P)):v.L(f(a),f(q),C,1.2)
    for i in range(3):v.L(f(T3[i]),f(T3[(i+1)%3]),c,2.4)
    for p,t,dx,dy in((A,"A",-12,16),(B,"B",-4,18),(Cc,"C",-5,-7),(P,"P",5,-7)):v.D(f(p),t,dx,dy)
F['h6']=svg(320,185,v.b,"左圖綠色是 △APB，右圖紅色是 △BPC。同一個圖畫兩次，方便比較。","兩個相似三角形")

# 第 7 題：把兩個三角形拿出來
v=V(1,16,150);q=math.sqrt(3);B=(0,0);D=(0,110);E=(110/q,110)
for a,z in((B,D),(D,E),(E,B)):v.L(a,z,G,2.2)
v.R_(D,B,E)
for p,t,dx,dy in((B,"B",-5,18),(D,"D",-8,-8),(E,"E",4,-6)):v.D(p,t,dx,dy)
v.T(B,"30°",4,-50,R);v.T(E,"60°",-37,17,R)
Fp=(185,60);A=(185-95*.5,60+95*q/2);Gg=(280,60);CHK+=[abs(math.dist(Fp,A)-95)<1e-9,abs(math.dist(B,E)-2*math.dist(D,E))<1e-9]
for a,z in((Fp,A),(Fp,Gg),(A,Gg)):v.L(a,z,R,2.2)
for p,t,dx,dy in((Fp,"F",-6,20),(A,"A",-5,-8),(Gg,"G",-2,20)):v.D(p,t,dx,dy)
v.T(Fp,"120°",6,-6,R);v.T(((Fp[0]+A[0])/2,(Fp[1]+A[1])/2),"s",-14,8);v.T(((Fp[0]+Gg[0])/2,60),"s",-4,19);v.T((110/q/2,55),"e",9,8)
F['h7']=svg(310,175,v.b,"左邊是 △BED，斜邊 BE＝e。右邊是 △AFG，兩腰都是 s。","拿出來看的兩個三角形")

# 第 8 題：夾角由小到大
v=V(20,14,92);rows8=[(30,"鈍角"),(math.degrees(math.acos(.4)),"直角"),(82,"銳角")];tt=""
for k,(t,n) in enumerate(rows8):
    y0=-6.2*k;t=math.radians(t);O_=(0,y0);X=(10,y0);Z=(4*math.cos(t),y0+4*math.sin(t))
    c2=math.dist(X,Z)**2;CHK+=[{"鈍角":c2<84-1e-9,"直角":abs(c2-84)<1e-9,"銳角":c2>84+1e-9}[n]]
    v.L(O_,X);v.L(O_,Z);v.L(Z,X);ang(v,Z,O_,X,15)
    v.T((5,y0),"10",-8,18);v.T(((Z[0])/2,(y0+Z[1])/2),"4",-18,-5);v.T(((10+Z[0])/2,(y0+Z[1])/2),"c",4,-7);v.T(O_,"θ",24 if k==0 else 15,-3 if k==0 else -5)
    v.T((10.6,y0+1.2),n,8,0,R)
F['h8']=svg(300,370,v.b,"紅色的角是 10 的對角。由上到下，θ 越來越大，紅色的角由鈍角變成直角，再變成銳角。","夾角改變時的三個三角形")

# 第 9 題：△APC
Rr=math.sqrt(53);d1,d2=28/Rr,45/Rr;P=(d2,d1);A=(-Rr,0);Cc=(Rr,0);CHK+=[abs(math.dist(P,A)-14)<1e-9,abs(math.dist(P,Cc)-4)<1e-9]
v=V(17,150,95);poly(v,(A,P,Cc),G);v.L(A,Cc);v.L(A,P,G,2.2);v.L(P,Cc,G,2.2);v.L(P,(d2,0),R,2,"5 4");v.R_(P,A,Cc);v.R_((d2,0),P,A)
for p,t,dx,dy in((A,"A",-16,6),(Cc,"C",7,6),(P,"P",-3,-9)):v.D(p,t,dx,dy)
v.T((d2,d1/2),"d₁",-22,4,R);v.T((0,0),"AC＝2R",-28,20)
F['h9']=svg(300,125,v.b,"兩股是 PA、PC；以 AC 為底時，高是 d₁。","三角形 APC 的兩種面積算法")

# 第 12 題：兩個全等的直角三角形
a=4*math.sqrt(30);S_=2*a;disc=S_*S_-4*468;b_=(S_-math.sqrt(disc))/2;c_=(S_+math.sqrt(disc))/2
B=(0,0);Cc=(a,0);ax=(c_*c_+a*a-b_*b_)/(2*a);A=(ax,math.sqrt(c_*c_-ax*ax));O,Ro=circ(A,B,Cc);p_=a+b_+c_
I=((a*A[0]+c_*Cc[0])/p_,a*A[1]/p_);Dm=(2*I[0]-A[0],2*I[1]-A[1]);T_=foot(I,A,B);M=(a/2,0)
CHK+=[abs(math.dist(I,T_)-6)<1e-9,abs(math.dist(A,T_)-a/2)<1e-9,abs(math.dist(I,T_)-math.dist(Dm,M))<1e-9,abs(math.dist(Dm,O)-13)<1e-9]
v=V(11,40,225);v.O(O,Ro);v.O(I,6,C,1.1,d="4 4");poly(v,(A,I,T_),G,.3);poly(v,(B,Dm,M),R,.3)
for p,t in((A,B),(B,Cc),(Cc,A)):v.L(p,t)
v.L(A,Dm,C,1.2,"4 4")
for p,t in((A,I),(I,T_),(T_,A)):v.L(p,t,G,2.4)
for p,t in((B,Dm),(Dm,M),(M,B)):v.L(p,t,R,2.4)
v.R_(T_,A,I);v.R_(M,B,Dm)
for p,t,dx,dy in((A,"A",-5,-9),(B,"B",-18,6),(Cc,"C",8,6),(I,"I",8,4),(Dm,"D",-5,20),(T_,"T",-17,0),(M,"M",-20,-7)):v.D(p,t,dx,dy)
F['h12']=svg(330,335,v.b,"綠色 △AIT 和紅色 △BDM 全等。虛線圓是內切圓。","兩個全等的直角三角形")

# 第 13 題：同一個角裡的小圓和大圓
h_=math.radians(28);u_=1/math.tan(h_);v=V(30,20,150);v.L((0,0),(8.4,0));v.L((0,0),(4.6*math.cos(2*h_)/math.sin(2*h_),4.6));v.L((0,0),(8,8*math.tan(h_)),C,1.2,"4 4")
for r_,c in((1,G),(2,R)):
    ce=(r_*u_,r_);v.O(ce,r_,c,2);v.L(ce,(ce[0],0),c,2);v.D(ce,c=c);v.D((ce[0],0),c=c);CHK+=[abs(math.dist(ce,foot(ce,(0,0),(math.cos(2*h_),math.sin(2*h_))))-r_)<1e-9]
v.T((u_,.5),"1",-12,5,G);v.T((2*u_,1),"2",6,5,R)
for r_,y,c in((1,18,G),(2,38,R)):
    x1,y1=v.p((0,0));x2=v.p((r_*u_,0))[0];v.b+=f'<path d="M{x1},{y1+y-8} v8 H{x2:.1f} v-8" fill="none" stroke="{c}" stroke-width="1.6"/><text x="{x2+6:.1f}" y="{y1+y+4}" fill="{c}">{"u" if r_==1 else "2u"}</text>'
v.T((0,0),"B",-15,0)
F['h13']=svg(290,202,v.b,"小圓半徑 1，大圓半徑 2。從 B 到切點的長度，大圓剛好是小圓的 2 倍。","同一個角裡的兩個圓")

# 第 14 題：求高
h=math.sqrt(15);v=V(12,136,80);X=(-10,0);Y=(14,0);A=(-5,h);B=(7,h);M=(1,h);P=(0,0);CHK+=[abs(math.dist(M,P)-4)<1e-9]
v=V(12,128,82);v.L(X,Y);v.L(X,A);v.L(A,B);v.L(B,Y);v.L(A,(-5,0),G,1.4,"5 4");v.L(B,(7,0),G,1.4,"5 4");poly(v,(M,P,(1,0)),R,.3);v.L(M,P,R,2.4);v.L(M,(1,0),R,2.4)
for p,t,dx,dy in((X,"X",-6,20),(Y,"Y",-4,20),(A,"A",-5,-9),(B,"B",-5,-9),(M,"M",-5,-9),(P,"P",-11,20),((1,0),"M′",3,20),((-5,0),"A′",-6,20),((7,0),"B′",-6,20)):v.D(p,t,dx,dy)
v.T((.5,h/2),"4",-16,2,R);v.T((1,h/2),"h",5,6,R)
for x1,x2,y,t in((-5,0,-3,"5"),(0,7,-3,"7"),(1,7,-4.9,"6")):
    v.L((x1,y),(x2,y),C,1);v.L((x1,y-.3),(x1,y+.3),C,1);v.L((x2,y-.3),(x2,y+.3),C,1);v.T(((x1+x2)/2,y),t,-4,-6)
F['h14']=svg(312,152,v.b,"PB′＝7，M′B′＝6，所以 PM′＝1。紅色是要用的直角三角形。","用直角三角形求高")

# 第 15 題：六個根兩兩相乘
L6="aaabbb";b="";cnt={}
for i,t in enumerate(L6):
    b+=f'<text x="{57+36*i}" y="22" text-anchor="middle">{t}</text><text x="20" y="{54+34*i}" text-anchor="middle">{t}</text>'
    for j in range(6):
        k=L6[i]+L6[j];on=j>i;c=R if k=="ab" else G
        if on:cnt[k]=cnt.get(k,0)+1
        b+=f'<rect x="{40+36*j}" y="{32+34*i}" width="34" height="32" rx="3" fill="{c if on else "none"}" fill-opacity=".2" stroke="{C}" stroke-opacity="{1 if on else .15}"/>'
        if on:b+=f'<text x="{57+36*j}" y="{54+34*i}" text-anchor="middle" fill="{c}">{"ab" if k=="ab" else k[0]+"²"}</text>'
CHK+=[cnt=={"aa":3,"bb":3,"ab":9}]
F['h15']=svg(262,242,b,"每兩個根只乘一次，所以只填右上半。綠色是平方，共 3＋3 個；紅色是 ab，共 9 個。","六個根兩兩相乘的表")
