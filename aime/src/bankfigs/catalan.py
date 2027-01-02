# 卡塔蘭數的一一對應證明（第 62 題的補充）；R＝右（甲得票）、U＝上（乙得票）。起點 (0,-1)，不能碰到 y=x，起點折過去是 (-1,0)
from itertools import combinations
S0=(0,-1)
def walk(s,p=S0):
    out=[p]
    for ch in s:p=(p[0]+(ch=="R"),p[1]+(ch=="U"));out.append(p)
    return out
def grid(v,x0,y0,x1,y1):
    for i in range(x0,x1+1):v.L((i,y0),(i,y1),C,.5)
    for j in range(y0,y1+1):v.L((x0,j),(x1,j),C,.5)
def path(v,pts,c,w=4):
    for a,b in zip(pts,pts[1:]):v.L(a,b,c,w)
good=lambda n:[s for s in ("".join("R" if i in k else "U" for i in range(2*n)) for k in combinations(range(2*n),n)) if all(y<x for x,y in walk(s))]
flip=lambda s:s.translate(str.maketrans("RU","UR"))

# 一條合格的路徑
s="RRURUURU";pts=walk(s);CHK+=[s in good(4),pts[-1]==(4,3),[p for p in pts if p[0]==p[1]+1]==[(0,-1),(3,2),(4,3)]]
v=V(46,62,196);grid(v,0,-1,4,3);v.L((-.3,-.3),(3.7,3.7),R,1.8,"6 4");path(v,pts,G)
v.D((0,-1));v.D((4,3));v.D((3,2),c=C)
v.T((0,-1),"(0,−1)",-48,20);v.T((4,3),"(4,3)",8,6);v.T((3,2),"平手",7,18);v.T((3.7,3.7),"y＝x",6,2,R)
v.T((2,-1),"甲得票 →",-26,24);v.T((0,1.4),"乙",-26,0);v.T((0,1.4),"得",-26,18);v.T((0,1.4),"票",-26,36);v.T((0,1.4),"↑",-25,-18)
F['cat1']=svg(310,276,v.b,"n＝4 的例子：右右上右上上右上。路徑沒有碰到紅色虛線 y＝x。","沒有碰到直線 y＝x 的路徑")

# n＝3 的五條
g3=sorted(good(3));CHK+=[len(good(1))==1,len(good(2))==2,len(g3)==5,len(good(4))==14,len(good(5))==42]
v=V(26,10,68)
for k,s in enumerate(g3):
    o=(k*4,0) if k<3 else ((k-3)*4+2,-4.8)
    sh=lambda q:(q[0]+o[0],q[1]+o[1])
    for i in range(4):v.L(sh((i,-1)),sh((i,2)),C,.5);v.L(sh((0,i-1)),sh((3,i-1)),C,.5)
    v.L(sh((0,0)),sh((2,2)),R,1.6,"5 4");path(v,[sh(q) for q in walk(s)],G,3.4)
    v.T(sh((1.5,-1)),s.replace("R","右").replace("U","上"),-45,20)
F['cat2']=svg(306,246,v.b,"n＝3 的 5 條合格路徑，都沒有碰到紅色虛線。","n 等於 3 的五條路徑")

# 把 P 之前折過去
a,b="RUU","RRUUR";p1=walk(a);P=p1[-1];o=walk(b,P);r=walk(flip(a),(-1,0))
CHK+=[all(y<x for x,y in p1[:-1]),P==(1,1),o[-1]==(4,3),r[-1]==P,all((y,x)==q for (x,y),q in zip(p1,r))]
v=V(46,106,208);grid(v,-1,-1,4,3);v.L((-1.2,-1.2),(3.7,3.7),C,1.6,"6 4")
path(v,p1,G);path(v,o,G);path(v,r,R)
v.D((0,-1));v.D((4,3));v.D((-1,0),c=R);v.b+=f'<circle cx="{v.p(P)[0]}" cy="{v.p(P)[1]}" r="6" fill="{C}"/>'
v.T(P,"P",8,18);v.T((0,-1),"(0,−1)",-8,22,G);v.T((4,3),"(4,3)",-16,-9);v.T((-1,0),"(−1,0)",-50,5,R);v.T((3.7,3.7),"y＝x",-44,2)
F['cat3']=svg(318,284,v.b,"綠線是不合格的路徑，P 是第一次碰到 y＝x 的地方。紅線是把 P 之前折過去，起點由 (0,−1) 變成 (−1,0)。","把 P 之前的路徑折到 y＝x 的另一邊")

# 中途不能平手
s="RRURRUUU";pts=walk(s);CHK+=[all(x>y+1 for x,y in pts[1:-1]),pts[1]==(1,-1),pts[-2]==(4,2),pts[-1]==(4,3)]
v=V(46,44,166);grid(v,0,-1,4,3);v.L((0,-1),(4.3,3.3),R,1.8,"6 4")
path(v,pts[1:-1],G);path(v,pts[:2],C);path(v,pts[-2:],C)
for q,t,dx,dy in(((0,-1),"(0,−1)",-22,22),((1,-1),"(1,−1)",-10,22),((4,2),"(4,2)",10,6),((4,3),"(4,3)",10,12)):v.D(q,t,dx,dy)
F['cat4']=svg(300,244,v.b,"n＝4 的例子。頭尾兩步固定，中間的綠線不能碰到紅色虛線 y＝x－1。","中途不平手的路徑")
