// 微積分進度整合（calculus.html 用）。查證日期 2026-12-29。
// 康橋：公開課程地圖的單元起訖週（全年 1–40 週，換算見 nav.js 的 CAL）
// 台北美國學校：學校只公布課程內容，月份是推估。AB、BC 依 College Board 建議節數，按學校行事曆的上課日等比例分配，並假設 4/23 前上完
// IB：依 IB 官方大綱列有沒有這個主題；兩校都沒有公布各主題的月份
window.CALC={checked:"2026 年 12 月 29 日",
courses:[
 {id:"kab",school:"康橋",n:"AP Calculus AB",who:"G11、G12 都開。想拿 AP 成績、第一次學微積分的學生",pre:"學校寫：上完四年的高中數學",scope:"大學第一學期的微積分：極限、微分、積分、基本微分方程、面積與體積",exam:"ap",src:"https://kcistp-public.rubiconatlas.org/course-map/1227/unit-calendar/year?yearId=2027"},
 {id:"kbc",school:"康橋",n:"AP Calculus BC",who:"G11、G12。數學底子好，之後想念理工的學生",pre:"G11 Precalculus（要老師同意），或 AP Calculus AB 考到 4、5 分",scope:"AB 全部，再加分部積分、部分分式、瑕積分、邏輯斯、弧長、參數式、極坐標、級數",exam:"ap",src:"https://kcistp-public.rubiconatlas.org/course-map/1455/unit-calendar/year?yearId=2027"},
 {id:"kc",school:"康橋",n:"Calculus（一般）",who:"G12。想先認識微積分，不考 AP 的學生",pre:"Precalculus",scope:"極限、微分、積分到面積與體積；最後五週準備大學分班考",exam:"none",src:"https://kcistp-public.rubiconatlas.org/course-map/1222/unit-calendar/year?yearId=2027"},
 {id:"tab",school:"台北美國學校",n:"AP Calculus AB",who:"修完 Honors Precalculus 的學生",pre:"Honors Precalculus，加數學科推薦",scope:"和康橋 AB 相同，都照 College Board 大綱",exam:"ap",must:1,src:"https://www.tas.edu.tw/academics/upper-school/curriculum/upper-school-curriculum-posts/~board/upper-school-curriculum/post/ap-calculus-ab-umat13"},
 {id:"tbc",school:"台北美國學校",n:"AP Calculus BC",who:"數學能力強的學生；不一定要先修 AB",pre:"AP Calculus AB 或 Honors Precalculus，加數學科推薦",scope:"和康橋 BC 相同，另外有專題",exam:"ap",must:1,src:"https://www.tas.edu.tw/academics/upper-school/curriculum/upper-school-curriculum-posts/~board/upper-school-curriculum/post/ap-calculus-bc-umat14"},
 {id:"tc",school:"台北美國學校",n:"Calculus（一般）",who:"想先認識微積分，不考 AP 的學生",pre:"Precalculus 或 Honors Precalculus，加數學科推薦",scope:"先複習函數，再上極限、微分和應用；積分只在最後入門",exam:"none",src:"https://www.tas.edu.tw/academics/upper-school/curriculum/upper-school-curriculum-posts/~board/upper-school-curriculum/post/calculus-umat121"},
 {id:"asl",school:"IB",n:"數學 AA SL",who:"兩校都開，兩年課。想學得完整、但不走理工的學生",pre:"台北美國學校：Honors Algebra 2。康橋沒寫",scope:"大綱建議微積分 28 小時：基本微分、極值、簡單積分和面積",exam:"aasl",src:"https://www.tas.edu.tw/academics/upper-school/curriculum/upper-school-curriculum-posts/~board/upper-school-curriculum/post/ibsl-math-analysis-approaches-1-umat41-2-umat42"},
 {id:"ahl",school:"IB",n:"數學 AA HL",who:"兩校都開，兩年課。之後想念數學、物理、工程的學生",pre:"康橋：Algebra 2，建議 Honors。台北美國學校：Honors Algebra 2 或 Honors Precalculus",scope:"大綱建議 55 小時：SL 全部，再加隱微分、分部積分、微分方程、馬克勞林級數",exam:"aahl",src:"https://kcistp-public.rubiconatlas.org/course-map/1500/unit-calendar/year?yearId=2027"},
 {id:"isl",school:"IB",n:"數學 AI SL",who:"兩校都開，兩年課。重統計和計算機應用，適合商管、社會科學",pre:"台北美國學校：Algebra 2。康橋沒寫",scope:"大綱建議 19 小時：多項式的微分、最佳化、用計算機求面積",exam:"aisl",src:"https://www.tas.edu.tw/academics/upper-school/curriculum/upper-school-curriculum-posts/~board/upper-school-curriculum/post/ibsl-math-applications-interpretation-1-umat31-2-umat32"},
 {id:"ihl",school:"IB",n:"數學 AI HL",who:"兩校都開，兩年課。想用數學建模的學生",pre:"台北美國學校：Honors Algebra 2 或 Honors Precalculus。康橋沒寫",scope:"大綱建議 41 小時：SL 全部，再加連鎖律、代換、體積、斜率場、聯立微分方程",exam:"aihl",src:"https://kcistp-public.rubiconatlas.org/course-map/1368/unit-calendar/year?yearId=2027"}],
exams:{
 ap:{date:"2027 年 5 月 10 日",form:"選擇 42 題、100 分鐘；非選 6 題、90 分鐘。各占一半，都有一部分不能用計算機"},
 none:{date:"沒有校外大考",form:""},
 aasl:{date:"2027 年 5 月 13、14 日",sure:0,form:"兩張考卷各 1 小時 30 分，第一張不能用計算機。考卷占 80%，數學報告占 20%"},
 aahl:{date:"2027 年 5 月 13、14、18 日",sure:0,form:"三張考卷：2 小時、2 小時、1 小時 15 分，第一張不能用計算機。考卷占 80%，數學報告占 20%"},
 aisl:{date:"2027 年 5 月 13、14 日",sure:0,form:"兩張考卷各 1 小時 30 分，都可用計算機。考卷占 80%，數學報告占 20%"},
 aihl:{date:"2027 年 5 月 13、14、18 日",sure:0,form:"三張考卷：2 小時、2 小時、1 小時 15 分，都可用計算機。考卷占 80%，數學報告占 20%"}},
// 康橋單元起訖週
units:{
 kab:{lim:[1,4],der:[5,8],chain:[10,13],ctx:[14,17],ana:[18,21],int:[22,25],de:[26,29],app:[30,32]},
 kbc:{lim:[1,3],der:[4,5],chain:[6,7],ctx:[8,9],ana:[11,13],int:[14,18],de:[19,20],app:[23,25],ser:[26,29],par:[30,31]},
 kc:{lim:[5,10],rule:[11,17],ana:[18,24],int:[25,29],app:[30,35],prep:[36,40]}},
// 逐月對照：康橋依單元週次寫出當月主題；台北美國學校是推估
months:[
 ["8 月",{kab:"極限（8/31 開學當週開始）",kbc:"極限（8/31 開學當週開始）",kc:"8/31 開學",tab:"極限的意義與求法",tbc:"極限的意義、連續",tc:"複習多項式與三角"}],
 ["9 月",{kab:"極限、連續；9/28 起導數定義",kbc:"極限、連續；9/21 起導數定義、微分法則",kc:"公開行事曆沒排單元；9/28 起極限",tab:"連續、中間值定理；月底導數定義",tbc:"導數定義、微分法則；月底連鎖律",tc:"複習指數與對數"}],
 ["10 月",{kab:"導數定義、乘法與除法法則",kbc:"連鎖律、隱微分；10/19 起相關變率、羅必達",kc:"極限、連續、導數定義",tab:"微分法則；月底連鎖律",tbc:"連鎖律、隱微分、相關變率、羅必達",tc:"極限"}],
 ["11 月",{kab:"連鎖律、隱微分、反函數微分",kbc:"11/9 起均值定理、極值與圖形、最佳化",kc:"微分法則、連鎖律（11/9 起）",tab:"連鎖律、隱微分；相關變率、羅必達",tbc:"均值定理、極值、最佳化；黎曼和",tc:"連續、導數定義"}],
 ["12 月",{kab:"直線運動、相關變率、羅必達；12/28 起均值定理",kbc:"黎曼和、基本定理、代換、分部積分",kc:"隱微分、相關變率；12/28 起極值",tab:"均值定理、極值與圖形",tbc:"基本定理、分部積分、部分分式、瑕積分",tc:"微分公式"}],
 ["1 月",{kab:"均值定理、極值與圖形、最佳化",kbc:"斜率場、分離變數、邏輯斯（1/4–1/15）",kc:"極值、均值定理、圖形",tab:"最佳化；中旬起黎曼和、基本定理",tbc:"斜率場、分離變數、邏輯斯；面積",tc:"連鎖律、隱微分"}],
 ["2 月",{kab:"2/15 開學：黎曼和、基本定理",kbc:"2/22 起平均值、面積",kc:"2/15 開學：最佳化、反導函數",tab:"基本定理、代換；月底斜率場",tbc:"面積、體積、弧長；月底參數式",tc:"變化率與相關變率"}],
 ["3 月",{kab:"代換積分；3/15 起斜率場",kbc:"體積、弧長；3/15 起級數",kc:"定積分、基本定理（3/8 起）",tab:"分離變數；面積",tbc:"參數式、向量、極坐標；級數收斂",tc:"極值與圖形"}],
 ["4 月",{kab:"分離變數；4/12 起面積與體積",kbc:"泰勒級數（到 4/9）；4/12–4/23 參數式、極坐標，之後複習",kc:"代換；4/12 起面積與體積",tab:"面積、體積；月底複習",tbc:"級數檢定、泰勒；月底複習",tc:"最佳化"}],
 ["5 月",{kab:"複習一週；5/10 AP 考試",kbc:"複習；5/10 AP 考試",kc:"面積、體積、平均值；5/24 起分班考準備",tab:"複習；5/10 AP 考試",tbc:"複習；5/10 AP 考試",tc:"積分入門"}],
 ["6 月",{kab:"公開行事曆沒排單元",kbc:"公開行事曆沒排單元",kc:"分班考準備：函數、三角、微分、積分複習",tab:"6/4 學年結束",tbc:"6/4 學年結束",tc:"總複習；6/4 學年結束"}]],
ibTime:[
 ["康橋 AA HL 第一年（G11）","全年都排微積分；3/1 起同時上代數與函數，3/29 起加上幾何","https://kcistp-public.rubiconatlas.org/course-map/1500/unit-calendar/year?yearId=2027"],
 ["康橋 AA HL 第二年（G12）","整個上學期（8/31–1/22）排微積分，同時上向量","https://kcistp-public.rubiconatlas.org/course-map/1062/unit-calendar/year?yearId=2027"],
 ["康橋 AI HL 第二年（G12）","12/21–3/12，剛好在函數單元之後","https://kcistp-public.rubiconatlas.org/course-map/1368/unit-calendar/year?yearId=2027"],
 ["康橋 AA SL（G12）","行事曆只把微積分標在最後一週，看不出真正的上課時間","https://kcistp-public.rubiconatlas.org/course-map/1369/unit-calendar/year?yearId=2027"],
 ["康橋 AI SL（G12）","G12 的行事曆沒有微積分單元；G11 的課沒有公開","https://kcistp-public.rubiconatlas.org/course-map/1422/unit-calendar/year?yearId=2027"],
 ["台北美國學校四門 IB 數學","兩年課，學校沒有公布哪個月教微積分",""]],
// 主題：[名稱, 說明, 康橋 AB 單元, 康橋 BC 單元, 康橋 Calculus 單元, 美國學校 AB, BC, Calculus, AA SL, AA HL, AI SL, AI HL]
// ""＝沒有；"?"＝學校沒寫明；康橋 Calculus 的 "?xxx"＝單元 xxx 的教學標準有列，沒寫會不會教；IB 欄 1＝有，文字＝只有一部分
topics:[
 ["極限與連續",[
  ["極限","$x$ 靠近某個數時，$f(x)$ 靠近多少","lim","lim","lim","8–9 月","8 月","10 月","看表格和圖估計",1,"看表格和圖估計","看表格和圖估計"],
  ["連續、中間值定理","圖形有沒有斷；中間的值一定會經過","lim","lim","lim","9 月","8–9 月","11 月","","只談觀念，不考檢驗","",""]]],
 ["微分",[
  ["導數定義","切線斜率，也是瞬間的變化率","der","der","lim","9 月","9 月","11 月","當成斜率與變化率","只對多項式用定義算","當成斜率與變化率","當成斜率與變化率"],
  ["微分法則","次方、乘法、除法，和三角、指數、對數","der","der","rule","10 月","9 月","12 月",1,1,"只有整數次方",1],
  ["連鎖律","一層包一層的函數怎麼微分","chain","chain","rule","10–11 月","9–10 月","1 月",1,1,"",1],
  ["隱微分","$x^2+y^2=25$ 這種沒解出 $y$ 的式子","chain","chain","rule","10–11 月","9–10 月","1 月","",1,"",""],
  ["反函數與反三角的微分","例如 $\\arctan x$","chain","chain","rule","11 月","10 月","?","","只有反三角","",""],
  ["相關變率","兩個量一起變，由一個速度求另一個","ctx","ctx","rule","11 月","10 月","2 月","",1,"",1],
  ["切線與線性近似","用切線估計附近的值","ctx","ctx","rule","11 月","10 月","?","只有切線、法線","只有切線、法線","只有切線、法線","只有切線、法線"],
  ["羅必達法則","處理 $\\frac00$、$\\frac{\\infty}{\\infty}$ 的極限","ctx","ctx","ana","11 月","10 月","?","",1,"",""],
  ["均值定理","平均速度一定在某一刻出現","ana","ana","ana","12 月","10–11 月","?","","","",""],
  ["極值與圖形","用 $f'$、$f''$ 判斷高低點和彎的方向","ana","ana","ana","12–1 月","11 月","3 月",1,1,"只用 $f'$",1],
  ["最佳化","求最大面積、最低成本","ana","ana","ana","1 月","11 月","4 月",1,1,1,1]]],
 ["積分",[
  ["黎曼和","用長方形或梯形估面積","int","int","int","1 月","11 月","?","","","只有梯形法","只有梯形法"],
  ["微積分基本定理","微分和積分互為反運算","int","int","int","1–2 月","11–12 月","?","只用來算定積分","只用來算定積分","用計算機算定積分","只用來算定積分"],
  ["代換積分","連鎖律倒過來用","int","int","int","2 月","12 月","?",1,1,"",1],
  ["分部積分","乘法法則倒過來用","","int","?app","","12 月","","",1,"",""],
  ["部分分式","把分式拆成簡單的再積分","","int","?app","","12 月","","",1,"",""],
  ["瑕積分","積到無限遠，或中間有斷點","","int","","","12 月","","","","",""]]],
 ["微分方程",[
  ["斜率場","用小線段畫出方程式的走勢","de","de","","2–3 月","12–1 月","","","","",1],
  ["歐拉法","一小步一小步估出解","","de","","","1 月","","",1,"",1],
  ["分離變數","把 $x$、$y$ 分到兩邊再積分","de","de","?app","3 月","1 月","","",1,"",1],
  ["邏輯斯成長","先快後慢，最後接近上限","","de","","","1 月","","","當分離變數的例子","",""],
  ["齊次方程、積分因子","AP 不考，IB 才有","","","","","","","",1,"",""]]],
 ["積分應用",[
  ["平均值與直線運動","由速度求位移和路程","app","app","app","3 月","1–2 月","","只有直線運動","只有直線運動","","只有直線運動"],
  ["面積","兩條曲線夾住的區域","app","app","app","3–4 月","1–2 月","?",1,1,"只到曲線與 $x$ 軸之間","只到曲線與坐標軸之間"],
  ["體積","旋轉體；AP 還有已知截面","app","app","app","4 月","2 月","?","","只有旋轉體","","只有旋轉體"],
  ["弧長","曲線有多長","","app","?app","","2 月","","","","",""]]],
 ["BC 才有的主題",[
  ["參數式與向量函數","$x$、$y$ 都由時間 $t$ 決定","","par","","","2–3 月","","","","",""],
  ["極坐標","用距離和角度描點，求面積","","par","","","3 月","","","","",""],
  ["級數收斂","無限多個數相加，會不會有答案","","ser","","","3–4 月","","","","",""],
  ["泰勒級數","用多項式逼近 $\\sin x$、$e^x$","","ser","","","4 月","","","只有馬克勞林級數","",""]]]],
// 先修：[主題, 為什麼需要, 要會什麼, 康橋什麼時候教, 自我檢查題, 答案]
pre:[
 ["函數","導數的定義就是把 $x+h$ 代進函數再相減。這一步不熟，第一個月就會卡住。",["代入式子，例如 $f(x+h)$","合成函數、反函數、分段函數","看圖說出定義域、增減、對稱"],"Precalculus 8/31–11/13（合成與反函數在 11/30 起的單元）","$f(x)=x^2$。先算 $\\dfrac{f(3+1)-f(3)}{1}$，再化簡 $\\dfrac{f(3+h)-f(3)}{h}$。","$$\\begin{aligned}\\frac{f(4)-f(3)}{1}&=16-9=7\\\\[4pt]\\frac{f(3+h)-f(3)}{h}&=\\frac{(9+6h+h^2)-9}{h}\\\\&=6+h\\end{aligned}$$"],
 ["因式分解與分式","求極限時，常要先約掉讓分母變成 $0$ 的因式。",["因式分解、約分、通分","有理化","漸近線和洞"],"Precalculus 11/9–12/4（多項式與有理函數）","化簡 $\\dfrac{x^2-4}{x-2}$（$x\\neq2$）。$x$ 靠近 $2$ 時，它靠近多少？","$$\\begin{aligned}\\frac{x^2-4}{x-2}&=\\frac{(x-2)(x+2)}{x-2}\\\\&=x+2\\end{aligned}$$所以靠近 $4$。"],
 ["指數與對數","微分方程、成長與衰退都用 $e^x$ 和 $\\ln x$。",["指數律、對數律","解指數與對數方程式","$e^x$ 與 $\\ln x$ 互為反函數"],"Precalculus 11/30–1/22；AP Precalculus 10/26–12/25","一杯細菌每小時變成 $2$ 倍，從 $5$ 個開始。幾小時後有 $40$ 個？","$$\\begin{aligned}5\\cdot2^t&=40\\\\2^t&=8\\\\t&=3\\end{aligned}$$$3$ 小時後。"],
 ["三角函數","AP 官方要求學生由單位圓熟記特殊角的值。三角微分一律用弧度。",["弧度、單位圓、特殊角","$\\sin$、$\\cos$、$\\tan$ 的圖形","基本恆等式、反三角函數"],"Precalculus 2/15–5/21","求 $\\sin\\dfrac{\\pi}{6}$ 和 $\\cos\\dfrac{\\pi}{3}$。","兩個都是 $\\dfrac12$。$\\dfrac{\\pi}{6}$ 是 $30^\\circ$，$\\dfrac{\\pi}{3}$ 是 $60^\\circ$。"],
 ["數列與級數（BC）","AP 官方要求 BC 學生先對數列、級數有基本認識，也要接觸過參數式和極坐標。",["等差、等比數列","$\\sum$ 記號","無窮等比級數"],"Algebra 2 3/22–4/16；Algebra 2 Honors 6/14 起；AP Precalculus 10/26 起。台北美國學校 Precalculus 的課程說明沒提到數列","$\\dfrac12+\\dfrac14+\\dfrac18+\\cdots$ 一直加下去，會靠近多少？","前兩項和是 $\\dfrac34$，前三項和是 $\\dfrac78$，每次都少一個最後加上的數。所以靠近 $1$。"]],
sources:[
 ["康橋公開課程地圖",[["數學課程清單","https://kcistp-public.rubiconatlas.org/all-public-curriculum/all-courses?subject=2"],["AP Calculus AB（G11）","https://kcistp-public.rubiconatlas.org/course-map/1227/unit-calendar/year?yearId=2027"],["AP Calculus AB（G12）","https://kcistp-public.rubiconatlas.org/course-map/1461/unit-calendar/year?yearId=2027"],["AP Calculus BC","https://kcistp-public.rubiconatlas.org/course-map/1455/unit-calendar/year?yearId=2027"],["Calculus（G12）","https://kcistp-public.rubiconatlas.org/course-map/1222/unit-calendar/year?yearId=2027"],["Precalculus","https://kcistp-public.rubiconatlas.org/course-map/1209/unit-calendar/year?yearId=2027"],["AP Precalculus","https://kcistp-public.rubiconatlas.org/course-map/1584/unit-calendar/year?yearId=2027"],["Algebra 2","https://kcistp-public.rubiconatlas.org/course-map/1169/unit-calendar/year?yearId=2027"],["Algebra 2 Honors","https://kcistp-public.rubiconatlas.org/course-map/1202/unit-calendar/year?yearId=2027"],["IB AA HL 第一年","https://kcistp-public.rubiconatlas.org/course-map/1500/unit-calendar/year?yearId=2027"],["IB AA HL 第二年","https://kcistp-public.rubiconatlas.org/course-map/1062/unit-calendar/year?yearId=2027"],["IB AA SL","https://kcistp-public.rubiconatlas.org/course-map/1369/unit-calendar/year?yearId=2027"],["IB AI HL","https://kcistp-public.rubiconatlas.org/course-map/1368/unit-calendar/year?yearId=2027"],["IB AI SL","https://kcistp-public.rubiconatlas.org/course-map/1422/unit-calendar/year?yearId=2027"]]],
 ["台北美國學校",[["2026–27 行事曆","https://www.tas.edu.tw/parent-post-announcements/~board/ka-12-parent-post-announcements/post/view-download-the-sy2627-calendar-for-the-next-academic-year"],["Calculus","https://www.tas.edu.tw/academics/upper-school/curriculum/upper-school-curriculum-posts/~board/upper-school-curriculum/post/calculus-umat121"],["AP Calculus AB","https://www.tas.edu.tw/academics/upper-school/curriculum/upper-school-curriculum-posts/~board/upper-school-curriculum/post/ap-calculus-ab-umat13"],["AP Calculus BC","https://www.tas.edu.tw/academics/upper-school/curriculum/upper-school-curriculum-posts/~board/upper-school-curriculum/post/ap-calculus-bc-umat14"],["Honors Precalculus","https://www.tas.edu.tw/academics/upper-school/curriculum/upper-school-curriculum-posts/~board/upper-school-curriculum/post/honors-precalculus-umat12"],["IB AA SL","https://www.tas.edu.tw/academics/upper-school/curriculum/upper-school-curriculum-posts/~board/upper-school-curriculum/post/ibsl-math-analysis-approaches-1-umat41-2-umat42"],["IB AA HL","https://www.tas.edu.tw/academics/upper-school/curriculum/upper-school-curriculum-posts/~board/upper-school-curriculum/post/ibhl-math-analysis-approaches-1-umat43-2-umat44"],["IB AI SL","https://www.tas.edu.tw/academics/upper-school/curriculum/upper-school-curriculum-posts/~board/upper-school-curriculum/post/ibsl-math-applications-interpretation-1-umat31-2-umat32"],["IB AI HL","https://www.tas.edu.tw/academics/upper-school/curriculum/upper-school-curriculum-posts/~board/upper-school-curriculum/post/ibhl-math-applications-interpretation-1-umat33-2-umat34"]]],
 ["College Board",[["2027 AP 考試日程","https://apstudents.collegeboard.org/exam-dates"],["AP Calculus AB 考試","https://apcentral.collegeboard.org/courses/ap-calculus-ab/exam"],["AP Calculus BC 考試","https://apcentral.collegeboard.org/courses/ap-calculus-bc/exam"],["AP 微積分課程大綱（PDF）","https://apcentral.collegeboard.org/media/pdf/ap-calculus-ab-and-bc-course-and-exam-description.pdf"]]],
 ["IB",[["數學課程總頁（新舊大綱的年份）","https://www.ibo.org/programmes/diploma-programme/curriculum/mathematics/"],["AA 大綱（PDF）","https://www.ibo.org/globalassets/new-structure/university-admission/pdfs/dp-mathematics-analysis-and-approaches-guide-en.pdf"],["AI 大綱（PDF）","https://www.ibo.org/globalassets/new-structure/university-admission/pdfs/dp-mathematics-applications-and-interpretation-guide-en.pdf"],["AA 課程簡介（考試占分，PDF）","https://www.ibo.org/contentassets/5895a05412144fe890312bad52b17044/subject-brief-dp-math-analysis-and-approaches-en.pdf"],["AI 課程簡介（考試占分，PDF）","https://www.ibo.org/contentassets/5895a05412144fe890312bad52b17044/subject-brief-dp-math-applications-and-interpretations-en.pdf"],["2026 年 5 月考程（各考卷時間長度，PDF）","https://www.ibo.org/globalassets/new-structure/programmes/dp/pdfs/may-2026-examination-schedule.pdf"],["2027 年 5 月考程，學校轉載：Montgomery 學區（PDF）","https://www.montgomeryschoolsmd.org/contentassets/0e8aef7c2af0479e8ccd4871a969b2c4/ap_ib-exam-calendar-2027---ap_ib-exam-calendar.pdf"],["2027 年 5 月考程，學校轉載：Luther College（PDF）","https://www.luthercollege.edu/wp-content/uploads/2026/05/May-2027-IB-Exam-Schedule.pdf"]]]]};
