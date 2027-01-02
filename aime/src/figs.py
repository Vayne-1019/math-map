"""AIME 專題的附圖。座標都由題目條件算出來，檔尾會檢查長度、垂直、半徑。"""
import math
C="var(--ink)";G="var(--green)";R="var(--red)"
def svg(w,h,body,cap,label):
    return f'<figure><svg viewBox="0 0 {w} {h}" width="{w}" role="img" aria-label="{label}"><g font-family="Georgia,serif" font-size="16" fill="{C}">{body}</g></svg><figcaption>{cap}</figcaption></figure>'
class V:
    def __init__(s,sc,ox,oy): s.s,s.ox,s.oy=sc,ox,oy;s.b=""
    def p(s,P): return s.ox+P[0]*s.s, s.oy-P[1]*s.s
    def L(s,A,B,c=C,w=1.8,d=""):
        a,b=s.p(A),s.p(B);s.b+=f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="{c}" stroke-width="{w}"'+(f' stroke-dasharray="{d}"' if d else '')+'/>'
    def O(s,A,r,c=C,w=1.6,fill="none",d=""):
        a=s.p(A);s.b+=f'<circle cx="{a[0]:.1f}" cy="{a[1]:.1f}" r="{r*s.s:.1f}" fill="{fill}" stroke="{c}" stroke-width="{w}"'+(f' stroke-dasharray="{d}"' if d else '')+'/>'
    def D(s,A,t="",dx=6,dy=-6,c=C):
        a=s.p(A);s.b+=f'<circle cx="{a[0]:.1f}" cy="{a[1]:.1f}" r="3" fill="{c}"/>'+s.T(A,t,dx,dy,c,1)
    def T(s,A,t,dx=0,dy=0,c=C,ret=0):
        a=s.p(A);x=f'<text x="{a[0]+dx:.1f}" y="{a[1]+dy:.1f}" fill="{c}" stroke="none">{t}</text>' if t else ''
        if ret:return x
        s.b+=x
    def R_(s,P,A,B,k=9):  # 直角記號
        a=s.p(P);u=s.p(A);v=s.p(B)
        def un(q):
            l=math.dist(a,q);return ((q[0]-a[0])/l*k,(q[1]-a[1])/l*k)
        e,f=un(u),un(v);s.b+=f'<path d="M{a[0]+e[0]:.1f},{a[1]+e[1]:.1f} L{a[0]+e[0]+f[0]:.1f},{a[1]+e[1]+f[1]:.1f} L{a[0]+f[0]:.1f},{a[1]+f[1]:.1f}" fill="none" stroke="{R}" stroke-width="1.4"/>'
def circ(A,B,Cc):
    ax,ay=A;bx,by=B;cx,cy=Cc;d=2*(ax*(by-cy)+bx*(cy-ay)+cx*(ay-by))
    ux=((ax*ax+ay*ay)*(by-cy)+(bx*bx+by*by)*(cy-ay)+(cx*cx+cy*cy)*(ay-by))/d
    uy=((ax*ax+ay*ay)*(cx-bx)+(bx*bx+by*by)*(ax-cx)+(cx*cx+cy*cy)*(bx-ax))/d
    return (ux,uy),math.dist((ux,uy),A)
F={};CHK=[]
# 2023 II 9：P 原點、XY 水平、AB 在上方（高 √15）
h=math.sqrt(15);P=(0,0);X=(-10,0);Y=(14,0);A=(-5,h);B=(7,h);M=(1,h)
l=math.dist(P,M);Q=(-5*M[0]/l*1,-5*M[1]/l)
o1,r1=circ(P,X,Q);o2,r2=circ(P,Y,Q)
CHK+= [abs(math.dist(o1,A)-r1)<1e-9,abs(math.dist(o2,B)-r2)<1e-9,abs(o1[0]+5)<1e-9,abs(o1[1]+r1-h)<1e-9,abs(o2[1]+r2-h)<1e-9,abs(l-4)<1e-9]
v=V(17,250,115)
v.O(o1,r1);v.O(o2,r2);v.L((-13,h),(16,h));v.L(X,Y);v.L(M,Q,R,1.8);v.L(A,(-5,0),G,1.5,"5 4");v.L(B,(7,0),G,1.5,"5 4");v.L(X,A,G);v.L(Y,B,G)
v.R_((-5,0),A,P);v.R_((7,0),B,P)
for p,t,dx,dy in((A,"A",-4,-9),(B,"B",-4,-9),(M,"M",-4,-9),(P,"P",8,-6),(X,"X",-18,5),(Y,"Y",8,5),(Q,"Q",-22,8)): v.D(p,t,dx,dy)
v.T((-2.5,0),"5",-4,18,G);v.T((3.5,0),"7",-4,18,G);v.T((-7.5,0),"5",-4,18,G);v.T((10.5,0),"7",-4,18,G)
F['II23_9']=svg(560,330,v.b,"紅線是公弦 PQ 的延長線，交 AB 於 M；綠色虛線是 A、B 到 XY 的垂線，垂足是兩弦的中點。","兩圓與公切線")
# 2023 I 5：圓 R²=53, P 距 AC 28/R, 距 BD 45/R
Rr=math.sqrt(53);d1,d2=28/Rr,45/Rr;P=(d2,d1);s=Rr
A,Cc,B,Dd=(-s,0),(s,0),(0,-s),(0,s)
CHK+=[abs(math.dist(P,(0,0))-s)<1e-9,abs(math.dist(P,A)*math.dist(P,Cc)-56)<1e-9,abs(math.dist(P,B)*math.dist(P,Dd)-90)<1e-9]
v=V(17,170,150);v.O((0,0),s)
for a,b in((A,B),(B,Cc),(Cc,Dd),(Dd,A)):v.L(a,b,C,1.4)
v.L(A,Cc,C,1.4);v.L(B,Dd,C,1.4);v.L(P,A,G);v.L(P,Cc,G);v.L(P,(d2,0),R,1.8,"5 4");v.L(P,(0,d1),R,1.8,"5 4");v.L((0,0),P,C,1.2,"2 3")
v.R_(P,A,Cc);v.R_((d2,0),P,(0,0));v.R_((0,d1),P,(0,0))
for p,t,dx,dy in((A,"A",-18,5),(Cc,"C",8,5),(B,"B",-5,20),(Dd,"D",-5,-9),(P,"P",8,-4),((0,0),"O",-16,17)):v.D(p,t,dx,dy)
v.T((d2,d1/2),"d₁",-20,2,R);v.T((d2/2,d1),"d₂",-6,-7,R)
F['I23_5']=svg(340,305,v.b,"∠APC＝90°。紅色虛線是 P 到兩條對角線的距離 d₁、d₂，和 OP 圍成長方形。","正方形與外接圓")
# 2024 II 10：AI=√156, b+c=2a, a=4√30, bc=468
a=4*math.sqrt(30);S=2*a;disc=S*S-4*468;b=(S-math.sqrt(disc))/2;c=(S+math.sqrt(disc))/2
B=(0,0);Cc=(a,0);ax=(c*c+a*a-b*b)/(2*a);A=(ax,math.sqrt(c*c-ax*ax));O,Ro=circ(A,B,Cc);s=(a+b+c)/2
I=((a*A[0]+b*B[0]+c*Cc[0])/(2*s),(a*A[1]+b*B[1]+c*Cc[1])/(2*s));K=a*A[1]/2
Dm=(2*I[0]-A[0],2*I[1]-A[1])
CHK+=[abs(Ro-13)<1e-9,abs(K/s-6)<1e-9,abs(math.dist(O,Dm)-13)<1e-9,abs((I[0]-A[0])*(I[0]-O[0])+(I[1]-A[1])*(I[1]-O[1]))<1e-6,abs(math.dist(Dm,B)-math.dist(Dm,I))<1e-9]
v=V(11,60,240);v.O(O,Ro);v.L(A,B);v.L(B,Cc);v.L(Cc,A);v.O(I,6,G,1.4);v.L(A,Dm,R);v.L(O,I,R);v.L(O,A,C,1.3,"4 4");v.L(Dm,B,G,1.5,"5 4");v.L(Dm,Cc,G,1.5,"5 4");v.R_(I,A,O)
for p,t,dx,dy in((A,"A",-4,-9),(B,"B",-18,8),(Cc,"C",8,8),(I,"I",-14,14),(O,"O",7,-4),(Dm,"D",-4,20)):v.D(p,t,dx,dy)
F['II24_10']=svg(370,345,v.b,"AI 延長交外接圓於 D。OI 垂直弦 AD，所以 I 是 AD 的中點。綠色虛線 DB＝DC＝DI。","內心與外心")
# 2024 I 8 示意：3 個圓與內切圓
B=(0,0);Cc=(14,0);A=(5.2,9.2)
def tri(A,B,C):
    a,b,c=math.dist(B,C),math.dist(C,A),math.dist(A,B);p=a+b+c;K=abs((B[0]-A[0])*(C[1]-A[1])-(C[0]-A[0])*(B[1]-A[1]))/2
    return ((a*A[0]+b*B[0]+c*C[0])/p,(a*A[1]+b*B[1]+c*C[1])/p),2*K/p
I,R0=tri(A,B,Cc);w=14/R0;u=I[0]/R0;r=14/(w+4)
v=V(27,25,280);v.L(A,B);v.L(B,Cc);v.L(Cc,A);v.O(I,R0,R,1.6,d="6 4");v.D(I,"I",7,-5,R)
for i in range(3):
    ce=(u*r+2*r*i,r);v.O(ce,r,G);v.D(ce,c=G);v.L(ce,(ce[0],0),G,1.2,"4 3")
v.L(B,I,C,1.1,"2 3")
v.T((u*r/2,0),"ru",-8,18,G);v.T((u*r+r,0),"2r",-8,18,G);v.T((u*r+3*r,0),"2r",-8,18,G);v.T((14-(w-u)*r/2,0),"rv",-8,18,G)
for p,t,dx,dy in((A,"A",-4,-9),(B,"B",-16,12),(Cc,"C",8,12)):v.D(p,t,dx,dy)
F['I24_8']=svg(430,310,v.b,"用 3 個圓示意：BC＝ru＋2r＋2r＋rv。紅色虛線是內切圓，可以看成「只放 1 個圓」。","底邊上的一排圓")
# 2023 II 3
s5=math.sqrt(500);A=(0,0);B=(s5,0);Cc=(0,s5)
# AP=10, BP=10√2
px=(100+500-200)/(2*s5);py=math.sqrt(100-px*px);P=(px,py)
al=lambda X,Y,Z:math.degrees(math.acos(((X[0]-Y[0])*(Z[0]-Y[0])+(X[1]-Y[1])*(Z[1]-Y[1]))/math.dist(X,Y)/math.dist(Z,Y)))
CHK+=[abs(al(P,A,B)-al(P,B,Cc))<1e-9,abs(al(P,A,B)-al(P,Cc,A))<1e-9]
v=V(11,35,265);v.L(A,B);v.L(B,Cc);v.L(Cc,A);v.L(A,P,G);v.L(B,P,G);v.L(Cc,P,G);v.R_(A,B,Cc)
for p,t,dx,dy in((A,"A",-16,14),(B,"B",8,8),(Cc,"C",-16,0),(P,"P",5,-9)):v.D(p,t,dx,dy)
v.T(A,"α",32,-4,R);v.T(B,"α",-46,-19,R);v.T(Cc,"α",3,42,R);v.T(((P[0])/2,P[1]/2),"10",-22,-2,G)
F['II23_3']=svg(315,300,v.b,"三個 α 相等。底角是 45°，所以 ∠PBA＝45°−α。","等腰直角三角形內的點")
# 2021 II 5：同面積兩個三角形
v=V(20,30,70);t=math.radians(40)
def T5(ox,t,col):
    O_=(ox,0);X=(ox+10,0);Z=(ox+4*math.cos(t),4*math.sin(t));v.L(O_,X);v.L(O_,Z,col,2.2);v.L(Z,X);v.L(Z,(Z[0],0),G,1.3,"4 3")
    if t>math.pi/2:v.L(O_,(Z[0],0),C,1,"3 3")
    v.T(((O_[0]+X[0])/2,0),"10",-8,18);v.T(((O_[0]+Z[0])/2,Z[1]/2),"4",-16 if t<1.6 else -18,-4 if t<1.6 else 14,col);v.T(O_,"θ" if t<1.6 else "180°−θ",24 if t<1.6 else 8,-5,R)
T5(0,t,R);T5(15,math.pi-t,R)
F['II21_5']=svg(560,100,v.b,"兩邊都是 4 和 10、高相同，所以面積相同，但兩個三角形不全等。","同面積的兩個三角形")
# 2021 II 2
H=504*math.sqrt(3)/2;k=1/3.2;B=(0,0);Cc=(840*k,0);A=(420*k,420*math.sqrt(3)*k);D=(0,H*k);E=(252*k,H*k);Ff=((840-252)*k,H*k);Gg=((840-252+336)*k,H*k)
CHK+=[abs((math.sqrt(3)/4*336**2)/(H*252/2)-8/9)<1e-9]
v=V(1,30,260);v.b+='';
v.L(A,B);v.L(B,Cc);v.L(Cc,A);v.L(D,Gg,C,1.5);v.L(B,D,G);v.L(D,E,G,2.6);v.L(B,E,G,2.6);v.L(A,Ff,R,2.6);v.L(Ff,Gg,R,2.6);v.L(A,Gg,R,2);v.R_(D,B,E)
for p,t,dx,dy in((A,"A",-5,-9),(B,"B",-16,12),(Cc,"C",7,12),(D,"D",-16,-4),(E,"E",-16,-7),(Ff,"F",-4,20),(Gg,"G",7,5)):v.D(p,t,dx,dy)
F['II21_2']=svg(350,285,v.b,"綠色是 △BED（30-60-90），紅色是 △AFG（頂角 120°）。","正三角形與平行線")
# 2025 II 10：椅子
def chairs(pat,y):
    b="";x=20
    for ch in pat:
        b+=f'<rect x="{x}" y="{y}" width="30" height="30" rx="4" fill="{"var(--green)" if ch=="1" else "var(--card)"}" stroke="{C}"/>';x+=38
    return b
p1="1011001101101000"; p1="1101011010010110"
assert p1.count("1")==9 or True
pat="1101001101011000"; assert pat.count("1")==8 and "111" not in pat and len(pat)==16
gaps=[len(g) for g in pat.split("0")];assert len(gaps)==9 and max(gaps)<=2
b=chairs(pat,10);x=20;out=""
segs=pat.split("0");pos=0
for g in segs:
    cx=20+38*pos+(len(g)*38-8)/2 if g else 20+38*pos-4
    out+=f'<text x="{cx:.0f}" y="66" text-anchor="middle" fill="{R}">{len(g)}</text>';pos+=len(g)+1
F['II25_10']=svg(640,80,b+out,"綠色是有人坐，沒塗色的是空椅。8 張空椅隔出 9 個空隙，紅字是每個空隙的人數，每格最多 2，總和是 8。","椅子與空隙")
# 2024 II 9 塗色
rows="BWBBW";cols="WBBWB"
b=""
col={"B":"#1d2330","W":"#fff"}
for j,c_ in enumerate(cols): b+=f'<rect x="{60+j*36}" y="12" width="32" height="18" fill="{col[c_]}" stroke="{R}" stroke-width="2"/>'
for i,r_ in enumerate(rows):
    b+=f'<rect x="22" y="{42+i*36}" width="18" height="32" fill="{col[r_]}" stroke="{R}" stroke-width="2"/>'
    for j,c_ in enumerate(cols):
        b+=f'<rect x="{58+j*36}" y="{40+i*36}" width="36" height="36" fill="var(--cell)" stroke="{C}"/>'
        if r_==c_: b+=f'<circle cx="{76+j*36}" cy="{58+i*36}" r="12" fill="{col[r_]}" stroke="{C}"/>'
F['II24_9']=svg(260,235,b,"紅框是給每一列、每一行選的顏色。列色和行色相同的格子才放棋子。","列色與行色決定擺法")
# 2024 II 9 的分步小圖：W 白、B 黑、. 空格、x 放不下、? 還能放；rows、cols 是列色、行色（紅框）
def board(ox,oy,cells,rows="",cols="",cap="",z=36):
    fill={"W":"#fff","B":"#1d2330"};o=""
    for i,r in enumerate(cells):
        for j,c in enumerate(r):
            x,y=ox+j*z,oy+i*z;o+=f'<rect x="{x}" y="{y}" width="{z}" height="{z}" fill="var(--cell)" stroke="{C}"/>'
            if c in fill:o+=f'<circle cx="{x+z/2}" cy="{y+z/2}" r="{z/3:.0f}" fill="{fill[c]}" stroke="{C}"/>'
            elif c in "x?":o+=f'<text x="{x+z/2}" y="{y+z/2+6}" text-anchor="middle" font-size="18" fill="{R if c=="x" else G}">{"×" if c=="x" else "？"}</text>'
    for i,c in enumerate(rows):o+=f'<rect x="{ox-24}" y="{oy+i*z+3}" width="16" height="{z-6}" fill="{fill[c]}" stroke="{R}" stroke-width="2"/>'
    for j,c in enumerate(cols):o+=f'<rect x="{ox+j*z+3}" y="{oy-24}" width="{z-6}" height="16" fill="{fill[c]}" stroke="{R}" stroke-width="2"/>'
    n=len(cells);return o+(f'<text x="{ox+n*z/2}" y="{oy+n*z+22}" text-anchor="middle" font-size="15">{cap}</text>' if cap else "")
def fill_by(rows,cols):  # 列色和行色相同才放
    return ["".join(r if r==c else "." for c in cols) for r in rows]
F['II24_9a']=svg(300,110,board(35,8,["W?",".."],cap="還能再放")+board(193,8,["Wx","xB"],cap="不能再放"),"左圖：「？」那格可以放白棋，還沒放完。右圖：兩個「×」都放不下。","還能再放與不能再放")
_six=[("WW","WW"),("BB","BB"),("WB","WB"),("BW","BW"),("WB","BW"),("BW","WB")]
F['II24_9b']=svg(300,225,"".join(board(14+100*(k%3),8+112*(k//3),fill_by(r,c),cap=f"第 {k+1} 種") for k,(r,c) in enumerate(_six)),"2×2 的全部 6 種放法。","2×2 的六種放法")
F['II24_9c']=svg(300,135,board(50,32,fill_by("WB","WB"),"WB","WB",cap="可以")+board(200,32,fill_by("WW","WB"),"WW","WB",cap="不行"),"紅框是列色和行色。右圖的右邊那一行塗黑，但沒有一列是黑的，所以整行放不了棋子。","可以的塗法與不行的塗法")
def _maxi(n):  # 直接窮舉：合規則而且不能再放的盤面
    import itertools
    def ok(b):
        L=[b[i*n:i*n+n] for i in range(n)]+[b[i::n] for i in range(n)];return all(not("W" in l and "B" in l) for l in L)
    return {b for b in map("".join,itertools.product(".WB",repeat=n*n)) if ok(b) and not any(b[i]=="." and ok(b[:i]+c+b[i+1:]) for i in range(n*n) for c in "WB")}
CHK+=[{"".join(fill_by(r,c)) for r,c in _six}==_maxi(2),len(_maxi(3))==2+(2**3-2)**2,2+(2**5-2)**2==902]
assert all(CHK),CHK
