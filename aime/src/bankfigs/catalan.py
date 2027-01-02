# 卡塔蘭數的一一對應證明（第 62 題的補充）；路徑用 R（右，甲得票）、U（上，乙得票）表示
from itertools import combinations
def walk(s,p=(0,0)):
    out=[p]
    for ch in s:p=(p[0]+(ch=="R"),p[1]+(ch=="U"));out.append(p)
    return out
def grid(v,w,h,x0=0,y0=0):
    for i in range(w+1):v.L((x0+i,y0),(x0+i,y0+h),C,.5)
    for j in range(h+1):v.L((x0,y0+j),(x0+w,y0+j),C,.5)
def path(v,pts,c,w=4,d=""):
    for a,b in zip(pts,pts[1:]):v.L(a,b,c,w,d)
good=lambda n:[s for s in ("".join("R" if i in k else "U" for i in range(2*n)) for k in combinations(range(2*n),n)) if all(y<=x for x,y in walk(s))]
flip=lambda s:s.translate(str.maketrans("RU","UR"))

# 一條合格的路徑
s="RRURUURU";pts=walk(s);CHK+=[s in good(4),[p for p in pts if p[0]==p[1]]==[(0,0),(3,3),(4,4)]]
v=V(46,62,222);grid(v,4,4);v.L((0,0),(4.3,4.3),R,1.8,"6 4");path(v,pts,G)
v.D((0,0));v.D((4,4));v.D((3,3),c=R)
v.T((0,0),"(0,0)",-38,20);v.T((4,4),"(4,4)",8,14);v.T((3,3),"平手",-40,-4,R)
v.T((2,0),"甲得票 →",-34,24);v.T((0,2.4),"乙",-26,0);v.T((0,2.4),"得",-26,18);v.T((0,2.4),"票",-26,36);v.T((0,2.4),"↑",-25,-18)
F['cat1']=svg(310,256,v.b,"n＝4 的例子：右右上右上上右上。紅色虛線是對角線，路徑沒有跑到它的上面。","沒有越過對角線的路徑")

# n＝3 的五條
g3=sorted(good(3));CHK+=[len(good(1))==1,len(good(2))==2,len(g3)==5,len(good(4))==14,len(good(5))==42]
v=V(26,10,92)
for k,s in enumerate(g3):
    o=(k*4,0) if k<3 else ((k-3)*4+2,-4.8)
    sh=lambda q:(q[0]+o[0],q[1]+o[1])
    grid(v,3,3,*o);v.L(o,sh((3,3)),R,1.4,"5 4");path(v,[sh(q) for q in walk(s)],G,3.4)
    v.T(sh((1.5,0)),s.replace("R","右").replace("U","上"),-45,20)
F['cat2']=svg(306,244,v.b,"n＝3 的 5 條合格路徑。","n 等於 3 的五條路徑")

# 翻轉
a,b="RUU","RRUUR";p1=walk(a);P=p1[-1];o=walk(b,P);r=walk(flip(b),P)
CHK+=[all(y<=x for x,y in p1[:-1]),P==(1,2),o[-1]==(4,4),r[-1]==(3,5),all((y-1,x+1)==q for (x,y),q in zip(o,r))]
v=V(46,44,262);grid(v,4,5);v.L((-.4,.6),(4.4,5.4),C,1.6,"6 4")
path(v,p1,G);path(v,o,G);path(v,r,R)
v.D((0,0));v.D((4,4));v.D((3,5),c=R);v.b+=f'<circle cx="{v.p(P)[0]}" cy="{v.p(P)[1]}" r="6" fill="{C}"/>'
v.T(P,"P",-20,-7);v.T((0,0),"(0,0)",-16,22);v.T((4,4),"(4,4)",9,6,G);v.T((3,5),"(3,5)",-44,-8,R);v.T((4.4,5.4),"y＝x＋1",-4,-4)
F['cat3']=svg(310,292,v.b,"綠線是不合格的路徑，P 是第一次碰到虛線的地方。紅線是把 P 之後翻過來，終點由 (4,4) 變成 (3,5)。","把 P 之後的路徑翻過來")

# 中途不能平手
s="RRURRUUU";pts=walk(s);CHK+=[all(x>y for x,y in pts[1:-1]),pts[1]==(1,0),pts[-2]==(4,3)]
v=V(46,44,212);grid(v,4,4);v.L((0,0),(4,4),C,1.2,"3 4");v.L((1,0),(4.35,3.35),R,1.8,"6 4")
path(v,pts[1:-1],G);path(v,pts[:2],C,4);path(v,pts[-2:],C,4)
for q,t,dx,dy in(((0,0),"(0,0)",-16,22),((1,0),"(1,0)",-16,22),((4,3),"(4,3)",10,20),((4,4),"(4,4)",10,2)):v.D(q,t,dx,dy)
F['cat4']=svg(300,244,v.b,"n＝4 的例子。頭尾兩步固定，中間的綠線不能跑到紅色虛線 y＝x－1 的上面。","中途不平手的路徑")
