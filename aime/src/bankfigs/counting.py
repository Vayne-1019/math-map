# 2025 AIME II #3
BL="#3b82f6"
def edge(v,a,b,red):
    v.L(a,b,R if red else BL,3.6,"" if red else "9 6")
# 例子：h[列][欄] 由下往上 3 條橫線；w[列][欄] 直線
h=[[1,0],[0,1],[1,0]]
w=[[1,0,1],[0,1,0]]
CHK+=[h[r][c]+h[r+1][c]+w[r][c]+w[r][c+1]==2 for r in range(2) for c in range(2)]
v=V(100,40,240)
for r in range(3):
    for c in range(2): edge(v,(c,r),(c+1,r),h[r][c])
for r in range(2):
    for c in range(3): edge(v,(c,r),(c,r+1),w[r][c])
for x in range(3):
    for y in range(3): v.D((x,y))
F['n104']=svg(280,280,v.b,"實線＝紅，虛線＝藍。每個小正方形都是 2 紅 2 藍。","2×2 方格的一種塗法")
# 內邊的例子：上紅、右紅、下藍、左藍
up,rt,dn,lf=1,1,0,0
v=V(100,40,240)
for r in (0,2):
    for c in range(2): v.L((c,r),(c+1,r),C,1,"2 4")
for c in (0,2):
    for r in range(2): v.L((c,r),(c,r+1),C,1,"2 4")
edge(v,(1,1),(1,2),up);edge(v,(1,1),(2,1),rt);edge(v,(1,0),(1,1),dn);edge(v,(0,1),(1,1),lf)
reds={(0,1):(up,lf),(1,1):(up,rt),(0,0):(dn,lf),(1,0):(dn,rt)}
total=1
for (c,r),(a,b) in reds.items():
    n=2 if a!=b else 1;total*=n
    v.T((c+.5,r+.5),f"{n} 種",-17,6)
CHK+=[total==4,(up!=rt)+(rt!=dn)+(dn!=lf)+(lf!=up)==2]
v.D((1,1))
F['n104b']=svg(280,280,v.b,"內邊塗好後（紅實線、藍虛線），格中數字是該正方形外邊的塗法數。本例四格相乘是 4。","內邊與外邊的塗法數")
