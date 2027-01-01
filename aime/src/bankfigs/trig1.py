# trig1 附圖（44–49）。座標由題目條件算出。
def _al(A,B,t):
    l=math.dist(A,B);return (A[0]+(B[0]-A[0])*t/l,A[1]+(B[1]-A[1])*t/l)
def _poly(v,pts,fill,op=0.15):
    v.b+='<polygon points="'+" ".join("%.1f,%.1f"%v.p(p) for p in pts)+f'" fill="{fill}" fill-opacity="{op}" stroke="none"/>'

# 44
R_=(0,0);P=(15,0);Q=(0,20)
A=_al(P,Q,5);B=_al(Q,P,5);Cc=_al(Q,R_,5);D=_al(R_,Q,5);E=_al(R_,P,5);Fp=_al(P,R_,5)
CHK+=[abs(math.dist(P,Q)-25)<1e-9]+[abs(math.dist(a,b)-5)<1e-9 for a,b in((P,A),(Q,B),(Q,Cc),(R_,D),(R_,E),(P,Fp))]
v=V(13,50,290);_poly(v,[A,B,Cc,D,E,Fp],G)
for a,b in((P,Q),(Q,R_),(R_,P)):v.L(a,b)
for a,b in((A,Fp),(B,Cc),(D,E)):v.L(a,b,G,1.6)
for p,t,dx,dy in((P,"P",6,17),(Q,"Q",-16,-6),(R_,"R",-18,17),(A,"A",9,-2),(B,"B",9,-2),(Cc,"C",-19,6),(D,"D",-19,6),(E,"E",-5,20),(Fp,"F",-5,20)):v.D(p,t,dx,dy)
F['n44']=svg(320,320,v.b,"每個角落沿兩邊各量 5。","直角三角形扣掉三個角")

# 45
B=(-6,0);Cc=(6,0);A=(0,8);x=250/39
D=_al(A,B,x);E=_al(A,Cc,10-x);H=((A[0]+E[0])/2,(A[1]+E[1])/2)
CHK+=[abs(math.dist(A,B)-10)<1e-9,abs(math.dist(D,E)-x)<1e-9,abs(math.dist(E,Cc)-x)<1e-9,abs((D[0]-H[0])*(E[0]-A[0])+(D[1]-H[1])*(E[1]-A[1]))<1e-9]
def _base(foot):
    v=V(24,170,225)
    for a,b in((A,B),(B,Cc),(Cc,A)):v.L(a,b)
    v.L(D,E,G)
    if foot: v.L(D,H,R,1.6,"5 4");v.R_(H,D,A);v.D(H,"H",8,-2)
    for p,t,dx,dy in((A,"A",-5,-9),(B,"B",-17,8),(Cc,"C",8,8),(D,"D",-18,0),(E,"E",9,6)):v.D(p,t,dx,dy)
    return v
v=_base(False);F['n45']=svg(340,250,v.b,"AD＝DE＝EC。","等腰三角形中的三段等長線段")
v=_base(True);F['n45b']=svg(340,250,v.b,"H 是 AE 的中點。","作垂線 DH")

# 46：C 由 AS=7、BT=5 解出
A=(0,0);B=(13,0);P=(4,0);Q=(7,0);Cc=(65/38,7.3492787922)
O,Ro=circ(A,B,Cc)
def _again(c,q):
    dx,dy=q[0]-c[0],q[1]-c[1];t=-2*((c[0]-O[0])*dx+(c[1]-O[1])*dy)/(dx*dx+dy*dy);return (c[0]+t*dx,c[1]+t*dy)
S=_again(Cc,P);T=_again(Cc,Q)
CHK+=[abs(math.dist(A,S)-7)<1e-6,abs(math.dist(B,T)-5)<1e-6,abs(math.dist(S,T)-35/8)<1e-6]
v=V(20,50-(O[0]-Ro)*20,25+(O[1]+Ro)*20)
v.O(O,Ro);v.L(A,B);v.L(Cc,A);v.L(Cc,B);v.L(Cc,S,G);v.L(Cc,T,G);v.L(A,S,R,1.6);v.L(S,T,R,1.6,"5 4");v.L(T,B,R,1.6)
for p,t,dx,dy in((A,"A",-19,4),(B,"B",9,4),(Cc,"C",-13,-7),(P,"P",-18,17),(Q,"Q",8,-7),(S,"S",-9,20),(T,"T",4,19)):v.D(p,t,dx,dy)
F['n46']=svg(int(2*Ro*20+90),int(2*Ro*20+55),v.b,"P、Q 在 AB 上；CP、CQ 延長後交圓於 S、T。","圓內接三角形與兩條割線")

# 47：斜投影
h=6*math.sqrt(3)
hexa=[(12*math.cos(math.radians(a)),12*math.sin(math.radians(a))) for a in(240,300,0,60,120,180)]
A3=(*hexa[0],0);B3=(*hexa[1],0);C3=(*hexa[5],0);T3=(*hexa[0],h)
def pr(p):return (p[0]+0.35*p[1],0.5*p[1]+p[2])
K3=((B3[0]+C3[0])/2,(B3[1]+C3[1])/2,0)
CHK+=[abs(math.dist(A3,B3)-12)<1e-9,abs(math.dist(A3,C3)-12)<1e-9,abs(math.dist(A3,K3)-6)<1e-9,abs(math.degrees(math.atan2(h,math.dist(A3,K3)))-60)<1e-9]
def _prism(aux):
    v=V(10,185,215)
    _poly(v,[pr(T3),pr(B3),pr(C3)],G,0.18)
    for i in range(6):
        a,b=hexa[i],hexa[(i+1)%6]
        hid=i in(2,3,4)
        v.L(pr((*a,0)),pr((*b,0)),C,1.3,"4 4" if hid else "");v.L(pr((*a,h)),pr((*b,h)),C,1.3)
    for i in range(6):
        a=hexa[i];v.L(pr((*a,0)),pr((*a,h)),C,1.3,"4 4" if i in(3,4) else "")
    v.L(pr(A3),pr(B3),G,2.2);v.L(pr(A3),pr(C3),G,2.2);v.L(pr(A3),pr(T3),G,2.2);v.L(pr(B3),pr(C3),G,2,"6 3");v.L(pr(T3),pr(B3),G,2);v.L(pr(T3),pr(C3),G,2)
    if aux: v.L(pr(A3),pr(K3),R,1.8);v.L(pr(T3),pr(K3),R,1.8);v.D(pr(K3),"K",-2,-11,R)
    for p,t,dx,dy in((A3,"A",-6,20),(B3,"B",3,20),(C3,"C",-19,6),(T3,"A′",6,-7)):v.D(pr(p),t,dx,dy)
    return v
v=_prism(False);F['n47']=svg(370,300,v.b,"綠色是三角錐：A 和它的三個鄰點。","正六角柱中的三角錐")
v=_prism(True);F['n47b']=svg(370,300,v.b,"K 是 BC 中點，二面角是 ∠A′KA。","二面角的平面角")

# 48
O1=(0,0);O2=(30,0);E=(-10,0);Tu=(6,12);Tl=(6,-12)
T1=(-10+8*0.8,8*0.6);T2=(-10+32*0.8,32*0.6)
CHK+=[abs(math.dist(O1,T1)-6)<1e-9,abs(math.dist(O2,T2)-24)<1e-9,abs(T1[0]*(T1[0]+10)+T1[1]*T1[1])<1e-9]
def _tan(v,aux):
    for s in(1,-1): v.L((-13,-2.25*s),(23,24.75*s),C,1.5)
    v.L((6,-20),(6,20),C,1.5);v.O(O1,6,G);v.O(O2,24,G)
v=V(6,95,170);_poly(v,[E,Tu,Tl],R,0.12);_tan(v,False)
F['n48']=svg(430,340,v.b,"三條公切線圍出紅色底的三角形。","兩外切圓與三條公切線")
v=V(6,95,170);_tan(v,True);v.L((-13,0),(30,0),C,1,"4 4");v.L(O1,T1,R,1.6);v.L(O2,T2,R,1.6);v.R_(T1,E,O1);v.R_(T2,E,O2)
for p,t,dx,dy in((E,"E",-6,22),(O1,"O₁",-6,19),(O2,"O₂",-6,19)):v.D(p,t,dx,dy)
v.T(E,"θ",16,-1,R)
F['n48b']=svg(430,340,v.b,"紅色是兩個圓的半徑，各和外公切線垂直。","相似直角三角形")

# 49（示意 a=25、b=55）
def _pt(a):a=math.radians(a);return (200*math.cos(a)**2,200*math.cos(a)*math.sin(a))
O=(0,0);P=(200,0);Q=_pt(25);Rr=_pt(55);M=(100,0)
CHK+=[abs(math.dist(M,Q)-100)<1e-9,abs(math.dist(M,Rr)-100)<1e-9,abs(Q[0]*(Q[0]-200)+Q[1]**2)<1e-6]
def _b49(v):
    v.L(O,P);v.L(O,Q);v.L(Q,P);v.L(O,Rr);v.L(Rr,P);v.R_(Q,O,P);v.R_(Rr,O,P);v.L(Q,Rr,R,2)
    for p,t,dx,dy in((O,"O",-17,6),(P,"P",9,6),(Q,"Q",7,-7),(Rr,"R",-9,-10)):v.D(p,t,dx,dy)
v=V(1.6,30,185);_b49(v)
F['n49']=svg(385,205,v.b,"示意圖：∠POQ＝a°，∠POR＝b°。","兩個直角三角形共用斜邊 OP")
v=V(1.6,30,185);v.O(M,100,G);_b49(v);v.L(M,Q,G,1.5,"5 4");v.L(M,Rr,G,1.5,"5 4");v.D(M,"M",-7,19)
F['n49b']=svg(385,355,v.b,"Q、R 都在以 OP 為直徑的圓上。","以 OP 為直徑的圓")
v=V(3,60,255);_poly(v,[(30,0),(75,0),(75,45)],R,0.2);_poly(v,[(0,30),(0,75),(45,75)],R,0.2)
for a,b in(((0,0),(75,0)),((75,0),(75,75)),((75,75),(0,75)),((0,75),(0,0))):v.L(a,b)
v.L((30,0),(75,45),R,1.6);v.L((0,30),(45,75),R,1.6)
v.T((0,0),"0",-12,16);v.T((30,0),"30",-8,18);v.T((75,0),"75",-8,18);v.T((0,30),"30",-24,5);v.T((0,75),"75",-24,5);v.T((55,0),"a",0,36);v.T((0,52),"b",-38,0)
v.T((51,12),"a−b＞30",0,0,R);v.T((4,63),"b−a＞30",0,0,R)
F['n49c']=svg(310,300,v.b,"紅色區域是 QR＞100。","正方形中的幾何機率")
