# circle2 附圖（80–84）。座標由題目條件算出。
# 80
B=(0,0);Cc=(9,0);x=(25+81-100)/18;A=(x,math.sqrt(25-x*x));O,Ro=circ(A,B,Cc);M=(4.5,0)
D=(4.5,-(B[0]-O[0])*4.5/(B[1]-O[1]))
dx,dy=D[0]-A[0],D[1]-A[1];tt=-2*((A[0]-O[0])*dx+(A[1]-O[1])*dy)/(dx*dx+dy*dy);P=(A[0]+tt*dx,A[1]+tt*dy)
CHK+=[abs(math.dist(A,Cc)-10)<1e-9,abs(math.dist(A,P)-100/13)<1e-9,abs(math.dist(B,D)-225/22)<1e-9,abs((D[0]-Cc[0])*(Cc[0]-O[0])+(D[1]-Cc[1])*(Cc[1]-O[1]))<1e-9]
def _b80(aux):
    v=V(20,60,160);v.O(O,Ro)
    for a,b in((A,B),(B,Cc),(Cc,A)):v.L(a,b)
    v.L(B,D,G);v.L(Cc,D,G);v.L(A,D,R)
    if aux:v.L(D,M,C,1.3,"5 4");v.R_(M,D,Cc);v.D(M,"M",6,-7)
    for p,t,ex,ey in((A,"A",-10,-9),(B,"B",-19,5),(Cc,"C",9,5),(D,"D",-6,21),(P,"P",-19,16)):v.D(p,t,ex,ey)
    return v
H80=int(160-D[1]*20+30);W80=int(60+(O[0]+Ro)*20+20)
v=_b80(False);F['n80']=svg(W80,H80,v.b,"DB、DC 是切線，AD 和圓再交於 P。","三角形外接圓的兩條切線")
v=_b80(True);F['n80b']=svg(W80,H80,v.b,"M 是 BC 中點。","切線長 DB")

# 81
A=(0,0);Bx=(18,0);C1=(26,0);D=(40,0);E=(57,0);Fp=(73,0)
gx=(40**2-30**2+40**2-26**2)/(2*14);Gp=(gx,math.sqrt(40**2-(gx-26)**2))
CHK+=[abs(math.dist(C1,Gp)-40)<1e-9,abs(math.dist(D,Gp)-30)<1e-9,abs(math.dist(Bx,D)-22)<1e-9,abs(math.dist(C1,E)-31)<1e-9,abs(math.dist(D,Fp)-33)<1e-9]
v=V(5,25,155);v.L(A,Fp);v.L(Gp,Bx,G);v.L(Gp,E,G);v.L(Gp,C1,C,1.4,"5 4");v.L(Gp,D,C,1.4,"5 4")
for p,t,ex,ey in((A,"A",-5,20),(Bx,"B",-5,20),(C1,"C",-5,20),(D,"D",-5,20),(E,"E",-5,20),(Fp,"F",-5,20),(Gp,"G",-5,-10)):v.D(p,t,ex,ey)
F['n81']=svg(415,190,v.b,"綠色線段和 BE 圍成 △BGE。","直線上六點與線外一點")

# 82
r=12-6*math.sqrt(3);s=12+6*math.sqrt(3)  # 上底、下底
Bl=(-s/2,0);Br=(s/2,0);Tr=(r/2,6);Tl=(-r/2,6);I=(0,3)
def _dl(p,a,b):return abs((b[0]-a[0])*(p[1]-a[1])-(b[1]-a[1])*(p[0]-a[0]))/math.dist(a,b)
CHK+=[abs(_dl(I,a,b)-3)<1e-9 for a,b in((Bl,Br),(Br,Tr),(Tr,Tl),(Tl,Bl))]+[abs((r+s)/2*6-72)<1e-9]
def _b82(aux):
    v=V(14,190,125);v.O(I,3,G)
    for a,b in((Bl,Br),(Br,Tr),(Tr,Tl),(Tl,Bl)):v.L(a,b)
    if aux:v.L(Tl,(-r/2,0),R,1.6,"5 4");v.R_((-r/2,0),Tl,Br);v.T((-r/2,3),"6",-14,5,R);v.T((-(r+s)/4,0),"|r−s|/2",-26,19,R);v.T((-(r+s)/4,3),"12",-22,-4)
    return v
v=_b82(False);v.D(I,"",0,0);v.L(I,(0,0),R,1.4,"4 3");v.T((0,1.5),"3",6,5,R);v.T((0,6),"r",-3,-8);v.T((0,0),"s",-3,19)
F['n82']=svg(380,155,v.b,"圓和四邊都相切（圖中 r 是上底）。","有內切圓的等腰梯形")
v=_b82(True);F['n82b']=svg(380,155,v.b,"左邊的直角三角形：斜邊是腰，一股是高。","從上底端點作高")

# 83
A=(0,0);B=(0,12);Cc=(16,0);A2=(24,18);B2=(36,18);C2=(24,2)
CHK+=[abs(math.dist(A,B)-math.dist(A2,B2))<1e-9,abs(math.dist(A,Cc)-math.dist(A2,C2))<1e-9,abs(math.dist(B,Cc)-math.dist(B2,C2))<1e-9]
v=V(9,40,195)
v.L((-2,0),(39,0),C,0.8);v.L((0,-2),(0,20),C,0.8)
for pts,c in(((A,B,Cc),G),((A2,B2,C2),R)):
    for i in range(3):v.L(pts[i],pts[(i+1)%3],c,2)
for p,t,ex,ey,c in((A,"A",-16,17,G),(B,"B",-18,4,G),(Cc,"C",-4,19,G),(A2,"A′",-14,-8,R),(B2,"B′",4,-8,R),(C2,"C′",-22,4,R)):v.D(p,t,ex,ey,c)
F['n83']=svg(410,235,v.b,"綠色三角形旋轉後變成紅色三角形。","坐標平面上的旋轉")

# 84
h=math.sqrt(333**2-75**2);A=(0,0);B=(500,0);D=(-75,h);Cc=(575,h)
P=(129,h/2);Q=(371,h/2);Mm=(-37.5,h/2);N=(537.5,h/2)
def _ang(V_,a,b):
    u=(a[0]-V_[0],a[1]-V_[1]);w=(b[0]-V_[0],b[1]-V_[1]);return math.acos((u[0]*w[0]+u[1]*w[1])/math.hypot(*u)/math.hypot(*w))
CHK+=[abs(math.dist(A,D)-333)<1e-9,abs(math.dist(D,Cc)-650)<1e-9]+[abs(_ang(X,Y,P)-_ang(X,P,Z))<1e-9 for X,Y,Z in((A,B,D),(D,A,Cc))]+[abs(_ang(X,Y,Q)-_ang(X,Q,Z))<1e-9 for X,Y,Z in((B,A,Cc),(Cc,B,D))]
def _b84(aux):
    v=V(0.52,60,30+h*0.52)  # AB 在下、CD 在上
    for a,b in((A,B),(B,Cc),(Cc,D),(D,A)):v.L(a,b)
    for a,b in((A,P),(D,P),(B,Q),(Cc,Q)):v.L(a,b,G,1.6)
    v.L(P,Q,R,2)
    if aux:
        v.L(Mm,P,C,1.4,"5 4");v.L(Q,N,C,1.4,"5 4");v.R_(P,A,D);v.R_(Q,B,Cc);v.D(Mm,"M",-19,5);v.D(N,"N",8,5)
    for p,t,ex,ey in((A,"A",-14,18),(B,"B",6,18),(Cc,"C",6,-6),(D,"D",-14,-6),(P,"P",-5,-12),(Q,"Q",-6,-12)):v.D(p,t,ex,ey)
    return v
v=_b84(False);F['n84']=svg(420,225,v.b,"綠線是四條角平分線。","等腰梯形與角平分線")
v=_b84(True);F['n84b']=svg(420,225,v.b,"M、N 是兩腰中點。","角平分線交點在中位線上")
