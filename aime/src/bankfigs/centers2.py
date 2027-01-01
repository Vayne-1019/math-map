# 圓心、圓與立體那一組（題號 73–79）的附圖。座標都由題目條件算出。
def canvas(x0,x1,y0,y1,sc,pad=26):
    v=V(sc,pad-x0*sc,pad+y1*sc)
    return v,round((x1-x0)*sc+2*pad),round((y1-y0)*sc+2*pad)
def poly(v,pts,fill,op=0.16,stroke="none",w=1.6):
    s=" ".join("%.1f,%.1f"%v.p(p) for p in pts)
    v.b+=f'<polygon points="{s}" fill="{fill}" fill-opacity="{op}" stroke="{stroke}" stroke-width="{w}"/>'
def add(a,b,t=1):return (a[0]+t*b[0],a[1]+t*b[1])
def sub(a,b):return (a[0]-b[0],a[1]-b[1])
def unit(a):
    l=math.hypot(*a);return (a[0]/l,a[1]/l)
def foot(P,A,B):
    d=sub(B,A);t=((P[0]-A[0])*d[0]+(P[1]-A[1])*d[1])/(d[0]**2+d[1]**2);return add(A,d,t)
def incenter(A,B,Cc):
    a,b,c=math.dist(B,Cc),math.dist(Cc,A),math.dist(A,B);p=a+b+c
    return ((a*A[0]+b*B[0]+c*Cc[0])/p,(a*A[1]+b*B[1]+c*Cc[1])/p)
def ang(P,A,B):
    u,w=unit(sub(A,P)),unit(sub(B,P));return math.degrees(math.acos(max(-1,min(1,u[0]*w[0]+u[1]*w[1]))))

# ── 73：三角錐（斜投影）
def pr(x,y,z=0):return (x+0.75*y,z+0.4*y)
B3,C3,A3=(-12,0,0),(12,0,0),(0,16,0);O3=(0,3.5,0);D3=(0,3.5,25*math.sqrt(3)/2)
CHK+=[abs(math.dist(D3,P)-25)<1e-9 for P in (A3,B3,C3)]
CHK+=[abs(math.dist(A3,B3)-20)<1e-9,abs(math.dist(A3,C3)-20)<1e-9]
A,B,Cc,D,O,M=pr(*A3),pr(*B3),pr(*C3),pr(*D3),pr(*O3),(0,0)
v,w,h=canvas(-12,12,0,23.1,11)
v.L(A,B,C,1.4,"6 4");v.L(B,Cc);v.L(Cc,A);v.L(D,B);v.L(D,Cc);v.L(D,A)
for P in (A,B,Cc):v.L(O,P,G,1.5,"4 3")
v.L(D,O,R,2,"6 4")
k=1.4;toC=unit((12,-3.5));q=(k*toC[0],3.5+k*toC[1])
s=" ".join("%.1f,%.1f"%v.p(p) for p in (pr(0,3.5,k),pr(q[0],q[1],k),pr(q[0],q[1],0)))
v.b+=f'<polyline points="{s}" fill="none" stroke="{R}" stroke-width="1.4"/>'
for p,t,dx,dy in((A,"A",8,3),(B,"B",-16,14),(Cc,"C",4,18),(D,"D",-5,-9),(O,"O",-18,-5)):v.D(p,t,dx,dy)
v.T((0,0),"24",-8,19)
v.T(((B[0]+D[0])/2,(B[1]+D[1])/2),"25",-22,-2)
v.T(((Cc[0]+A[0])/2,(Cc[1]+A[1])/2),"20",6,14)
v.T(((B[0]+A[0])/2,(B[1]+A[1])/2),"20",-22,-4)
F['n73']=svg(w,h,v.b,"DO 垂直底面（紅色虛線）。綠色虛線 OA、OB、OC 一樣長，所以 O 是底面的外心。","三角錐和它的高")

# ── 74：LI=2、LD=3，角 C 取 70 度
half=math.radians(35);Rr=5/(2*math.sin(half));O=(0,0);D=(0,-Rr)
d=5*math.sin(half);yAB=-Rr+d;xa=math.sqrt(Rr*Rr-yAB*yAB);A,B=(-xa,yAB),(xa,yAB)
L=(math.sqrt(9-d*d),yAB);u=unit(sub(L,D));I=add(D,u,5);Cc=add(D,u,25/3)
I2=incenter(A,B,Cc)
CHK+=[abs(math.hypot(*Cc)-Rr)<1e-9,math.dist(I,I2)<1e-9,abs(math.dist(L,I)-2)<1e-9,abs(math.dist(D,A)-5)<1e-9]
v,w,h=canvas(-Rr,Rr,-Rr,Rr,32)
v.O(O,Rr,C,1.4);poly(v,(D,A,L),G,0.18)
v.L(A,B);v.L(B,Cc);v.L(Cc,A);v.L(Cc,D,R,1.8);v.L(A,I,G,1.6);v.L(A,D,G,1.6)
for p,t,dx,dy in((A,"A",-17,5),(B,"B",8,5),(Cc,"C",0,-9),(D,"D",-5,20),(I,"I",9,0),(L,"L",8,16)):v.D(p,t,dx,dy)
v.T(add(I,sub(L,I),0.5),"2",-14,5,R);v.T(add(L,sub(D,L),0.5),"3",8,6,R)
F['n74']=svg(w,h,v.b,"D 是不含 C 的弧 AB 的中點。DA、DI 一樣長。","三角形、內心與外接圓")

# ── 75：八邊形
H_,A,B,Cc,D,E,Fp,Gp=(6,0),(17,0),(23,8),(23,19),(17,27),(6,27),(0,19),(0,8);J=(11.5,0)
oct_=[A,B,Cc,D,E,Fp,Gp,H_]
CHK+=[abs(math.dist(oct_[i],oct_[(i+1)%8])-(10 if i%2==0 else 11))<1e-9 for i in range(8)]
def base75(v):
    v.L((0,0),(23,0),C,1,"3 3");v.L((23,0),(23,27),C,1,"3 3");v.L((23,27),(0,27),C,1,"3 3");v.L((0,27),(0,0),C,1,"3 3")
    for i in range(8):v.L(oct_[i],oct_[(i+1)%8],C,1.8)
    for p in (B,Cc,D,E,Fp,Gp):v.L(J,p,C,1.1)
    for p,t,dx,dy in((A,"A",-5,18),(B,"B",8,5),(Cc,"C",8,5),(D,"D",-5,-9),(E,"E",-6,-9),(Fp,"F",-17,5),(Gp,"G",-18,5),(H_,"H",-7,18),(J,"J",-4,18)):v.D(p,t,dx,dy)
v,w,h=canvas(0,23,0,27,11,30)
base75(v)
v.T((3,27),"6",-4,-8,R);v.T((0,23),"8",-14,5,R)
F['n75']=svg(w,h,v.b,"虛線是 23×27 的長方形，四個角各切掉一個直角三角形。J 是 AH 的中點。","長方形切掉四角的八邊形")
W=[((J[0]+oct_[i][0]+oct_[i+1][0])/3,(J[1]+oct_[i][1]+oct_[i+1][1])/3) for i in range(7)]
v,w,h=canvas(0,23,0,27,11,30)
poly(v,W,G,0.18,G,2.2);base75(v)
for p in W:v.D(p,c=R)
F['n75b']=svg(w,h,v.b,"紅點是七個小三角形的重心，綠色是它們圍成的多邊形。","七個重心")

# ── 76：中點圓
a,b_,c=[math.sin(math.radians(t)) for t in (84,60,36)]
B,Cc=(0,0),(a,0);A=(c*math.cos(math.radians(60)),c*math.sin(math.radians(60)))
mid=lambda p,q:((p[0]+q[0])/2,(p[1]+q[1])/2)
D,E,Fp=mid(B,Cc),mid(A,Cc),mid(A,B);O,r=circ(D,E,Fp)
Gp,Hp,Jp=foot(A,B,Cc),foot(B,A,Cc),foot(Cc,A,B)
CHK+=[abs(math.dist(O,p)-r)<1e-9 for p in (Gp,Hp,Jp)]
CHK+=[abs(ang(A,B,Cc)-84)<1e-9,abs(ang(Cc,A,B)-36)<1e-9]
v,w,h=canvas(0,a,0,A[1],370)
v.L(A,B);v.L(B,Cc);v.L(Cc,A);v.O(O,r,G,1.6);v.L(D,E,C,1.1);v.L(E,Fp,C,1.1);v.L(Fp,D,C,1.1)
for p,t,dx,dy in((A,"A",-6,-9),(B,"B",-17,6),(Cc,"C",8,6),(D,"D",2,19),(E,"E",8,-3),(Fp,"F",-18,0),(Gp,"G",-9,19),(Hp,"H",8,-7),(Jp,"J",-16,-4)):v.D(p,t,dx,dy)
F['n76']=svg(w,h,v.b,"D、E、F 是三邊中點。綠色圓過這三點，又和三邊交於 G、H、J。","中點三角形的外接圓")

# ── 77：9、9、2（縮成底 2）
L_=9;hh=math.sqrt(L_*L_-1);A,B,Cc=(0,hh),(-1,0),(1,0);r=hh/(L_+1);ra=hh/(L_-1);I=(0,r);rho=r+2*ra
Ia,Ib,Ic=(0,-ra),(L_,hh),(-L_,hh)
CHK+=[abs(math.dist(I,Ia)-(rho-ra))<1e-9,abs(math.dist(I,Ib)-(rho+hh))<1e-9,math.dist(I,incenter(A,B,Cc))<1e-9]
CHK+=[abs(math.dist(Ib,foot(Ib,A,Cc))-hh)<1e-9]
v,w,h=canvas(-18,18,-(rho-r),2*hh,10,22)
v.O(Ib,hh,G,1.4);v.O(Ic,hh,G,1.4);v.O(Ia,ra,G,1.4);v.O(I,rho,R,1.8)
v.L((-17,0),(17,0),C,1,"5 4");v.L((-11,hh),(11,hh),C,1,"3 3")
for P in (B,Cc):
    d_=sub(P,A);v.L(A,add(A,d_,1.25),C,1,"5 4");v.L(A,add(A,d_,-0.75),C,1,"5 4")
v.L(A,B,C,2);v.L(B,Cc,C,2);v.L(Cc,A,C,2);v.L(I,Ib,R,1.2,"3 3")
v.D(A,"A",8,-7);v.D(B,"B",-17,-5);v.D(Cc,"C",7,-5);v.D(I,"I",-4,-8,R);v.D(Ib,"",0,0,G)
v.T(Ib,"(L, h)",-18,-10,G);v.T((rho,r),"ω",6,0,R)
F['n77']=svg(w,h,v.b,"照解出的比例畫。紅圓是 ω：下面的小旁切圓在它裡面相切，左右兩個大旁切圓在外面相切。","三個旁切圓和圓 ω")

# ── 78
B,Cc=(0,0),(32,0);A=(12,math.sqrt(900-144));X=(20,0);I1,I2=incenter(A,B,X),incenter(A,X,Cc)
CHK+=[abs(math.dist(A,B)-30)<1e-9,abs(math.dist(A,Cc)-34)<1e-9,abs(ang(A,I1,I2)-ang(A,B,Cc)/2)<1e-9]
v,w,h=canvas(0,32,0,A[1],11)
poly(v,(A,I1,I2),G,0.22)
v.L(A,B);v.L(B,Cc);v.L(Cc,A);v.L(A,X,C,1.4)
for P,Q in((A,I1),(I1,I2),(I2,A)):v.L(P,Q,G,2)
v.L(B,I1,C,1,"4 3");v.L(Cc,I2,C,1,"4 3")
for p,t,dx,dy in((A,"A",-6,-9),(B,"B",-16,12),(Cc,"C",7,12),(X,"X",-5,19),(I1,"I₁",-9,20),(I2,"I₂",-2,20)):v.D(p,t,dx,dy)
q=ang(X,A,B)
u1,u2=unit(sub(A,X)),(-1,0);p1,p2=add(X,u1,1.8),add(X,u2,1.8)
a1,a2=v.p(p1),v.p(p2)
v.b+=f'<path d="M{a1[0]:.1f},{a1[1]:.1f} A{1.8*11:.1f},{1.8*11:.1f} 0 0 0 {a2[0]:.1f},{a2[1]:.1f}" fill="none" stroke="{R}" stroke-width="1.5"/>'
v.T(X,"θ",-32,-12,R)
F['n78']=svg(w,h,v.b,"θ＝∠AXB。綠色是要算面積的 △AI₁I₂。","兩個小三角形的內心")

# ── 79
Rr=21/(2*math.sqrt(5));hx=math.sqrt(9.8);bx=3*math.sqrt(55)/5
O,O2,M=(0,1.5),(0,-1.5),(0,0);A,H_=(hx,5),(hx,2);B,Cc=(-bx,0),(bx,0);A1=(hx,-2)
u=unit((-3.5,hx))
def hit(sg):
    p=sub(H_,O);bq=p[0]*u[0]+p[1]*u[1];cq=p[0]**2+p[1]**2-Rr*Rr
    return add(H_,u,-bq+sg*math.sqrt(bq*bq-cq))
P1,P2=hit(1),hit(-1);X_,Y_=sorted((P1,P2),key=lambda p:math.dist(p,H_))
N=((X_[0]+Y_[0])/2,(X_[1]+Y_[1])/2)
CHK+=[abs(math.dist(O,p)-Rr)<1e-9 for p in (A,B,Cc,A1)]
CHK+=[abs(math.dist(H_,X_)-2)<1e-9,abs(math.dist(H_,Y_)-6)<1e-9,abs(math.dist(H_,A)-3)<1e-9,math.dist(foot(O,X_,Y_),foot(N,O,A))<1e-9,abs(math.dist(O2,H_)-Rr)<1e-9]
v,w,h=canvas(-Rr,Rr,-1.5-Rr,1.5+Rr,33,24)
v.O(O,Rr,C,1.5);v.O(O2,Rr,C,1.1,d="5 4")
v.L(A,B);v.L(B,Cc);v.L(Cc,A);v.L(A,A1,C,1.3);v.L(X_,Y_,R,2);v.L(O,A,G,1.8);v.L(O2,H_,G,1.8);v.L(O,O2,C,1,"3 3")
v.R_(N,A,X_,8)
for p,t,dx,dy in((A,"A",5,-7),(B,"B",-18,4),(Cc,"C",9,15),(H_,"H",-21,6),(X_,"X",6,-7) if X_[1]>Y_[1] else (X_,"X",7,15),(Y_,"Y",-6,-9) if Y_[1]>X_[1] else (Y_,"Y",4,18),(N,"N",-6,21),(O,"O",-18,0),(O2,"O′",-22,6),(A1,"A′",7,16),(M,"M",-19,17)):v.D(p,t,dx,dy)
F['n79']=svg(w,h,v.b,"虛線圓是 △HBC 的外接圓，圓心 O′。紅線 XY 是它在 H 的切線。","外接圓與鏡射的圓")
