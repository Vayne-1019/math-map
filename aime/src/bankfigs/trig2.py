# trig2 附圖（52）。θ 取 25° 示意。
def _sq(s,ang):
    r=s/math.sqrt(2);return [(r*math.cos(math.radians(a)+ang),r*math.sin(math.radians(a)+ang)) for a in(225,315,45,135)]
th=math.radians(25);a=10;t=a/(math.cos(th)+math.sin(th));s=t/(math.cos(th)+math.sin(th))
A4=_sq(a,0);I4=_sq(t,th);E4=_sq(s,0)
def _on(P,Q):  # Q 的每個頂點都在 P 的邊上（P 可斜放）
    def d(x,y,z):return abs((z[0]-y[0])*(x[1]-y[1])-(z[1]-y[1])*(x[0]-y[0]))/math.dist(y,z)
    return all(min(d(q,P[i],P[(i+1)%4]) for i in range(4))<1e-9 for q in Q)
CHK+=[_on(A4,I4),_on(I4,E4)]
v=V(28,170,165)
for pts,c in((A4,C),(I4,G),(E4,R)):
    for i in range(4):v.L(pts[i],pts[(i+1)%4],c,1.8)
for p,n,dx,dy in zip(A4,"ABCD",(-16,8,8,-16),(16,16,-6,-6)):v.D(p,n,dx,dy)
for p,n,dx,dy in zip(I4,"IJKL",(-4,10,-4,-17),(20,4,-9,6)):v.D(p,n,dx,dy,G)
for p,n,dx,dy in zip(E4,"EFGH",(6,-16,-17,6),(-6,-6,17,17)):v.D(p,n,dx,dy,R)
F['n52']=svg(340,330,v.b,"EF 和 AB 平行，IJKL 斜放在兩者之間。","三個巢狀正方形")

# 50：2016 AIME I #9，取到最大值 744 時的位置（B 超出 QR）
_a=math.asin(1/5);_t=(math.pi/2-_a)/2
_A=(0,0);_B=(40*math.cos(_t),40*math.sin(_t));_C=(31*math.cos(_t+_a),31*math.sin(_t+_a));_Q=(_B[0],0);_S=(0,_C[1]);_R=(_B[0],_C[1])
CHK+=[abs(_Q[0]*_S[1]-744)<1e-9,abs(math.dist(_A,_B)-40)<1e-9,abs(math.dist(_A,_C)-31)<1e-9,_B[1]>_R[1]]
v=V(8,40,240)
for a_,b_ in((_A,_Q),(_Q,_R),(_R,_S),(_S,_A)):v.L(a_,b_)
v.L(_R,_B,C,1.4,"4 4");v.L(_A,_B,G);v.L(_B,_C,G);v.L(_C,_A,G);v.R_(_Q,_A,_R)
for p_,t_,dx,dy in((_A,"A",-16,16),(_Q,"Q",6,16),(_R,"R",8,10),(_S,"S",-18,4),(_B,"B",8,-4),(_C,"C",-5,-10)):v.D(p_,t_,dx,dy)
v.T((_B[0]*.5,_B[1]*.5),"40",6,16,G);v.T((_C[0]*.5,_C[1]*.5),"31",-24,2,G)
F['n50']=svg(330,265,v.b,"綠色是△ABC。面積最大時，B 在 QR 的延長線上。","矩形 AQRS 與三角形 ABC")
