# 2024 AIME I #6：一條恰好轉向四次的路徑（右3上2右2上6右3）
moves=[(1,0,3),(0,1,2),(1,0,2),(0,1,6),(1,0,3)]
pts=[(0,0)]
for dx,dy,n in moves: pts.append((pts[-1][0]+dx*n,pts[-1][1]+dy*n))
CHK+=[pts[-1]==(8,8),len(moves)==5,sum(n for _,_,n in moves)==16]
v=V(32,32,282)
for i in range(9):
    v.L((i,0),(i,8),C,0.6);v.L((0,i),(8,i),C,0.6)
for a,b in zip(pts,pts[1:]): v.L(a,b,G,4)
for p in pts[1:-1]: v.D(p,c=R)
v.D(pts[0]);v.D(pts[-1])
v.T(pts[0],"起點",-16,22);v.T(pts[-1],"終點",-16,-10)
F['n62']=svg(320,315,v.b,"一個例子：5 段，紅點是 4 個轉向處。","8×8 方格上轉向四次的路徑")
# 2019 AIME II #5：2、4 號偶數椅空著
def pos(k,r): a=math.radians(90-30*(k-1));return (r*math.cos(a),r*math.sin(a))
v=V(1,170,170);v.O((0,0),72,C,1.4)
amb=[6,8,10,12];adv=[5,7,9,11,1]
for k in range(1,13):
    p=pos(k,115)
    if k in amb: v.O(p,18,R,2.4)
    elif k in adv: v.O(p,18,G,2,d="5 4")
    else: v.O(p,18,C,1)
    v.T(p,str(k),-4 if k<10 else -8,5)
    if k in amb: v.T(pos(k,147),"大使",-16,5,R)
v.T((0,0),"圓桌",-16,5)
CHK+=[len(amb)==4,all(k%2==0 for k in amb),all((k%12)+1 in adv and (k-2)%12+1 in adv for k in amb),len(adv)==5]
F['n68']=svg(340,340,v.b,"大使坐 6、8、10、12；顧問要從虛線的 5 張椅子（5、7、9、11、1）選 4 張。","圓桌上的十二張椅子")
