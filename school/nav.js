// 兩頁共用的選單，和 math-map.html 的主選單一致；data-page 指定目前頁
(()=>{const idx=document.body.dataset.page==='index'?'':'index.html',m='../math-map.html#';
document.body.insertAdjacentHTML('afterbegin',`<header class="top"><div class="bar"><a class="brand" href="${m}home">數學教學網頁</a>
<nav id="site" aria-label="主選單"><a href="${m}map" data-t="contest">競賽數學</a><a href="${idx}#intl" data-t="intl">國際學校</a><a href="${idx}#tw" data-t="tw">國內學校</a><a href="study.html" data-t="study">學習站</a><a href="${idx}#calendar" data-t="calendar">考試日曆</a></nav>
<nav id="nav" aria-label="競賽數學" hidden>${[['map','單元地圖'],['books','書本/專題'],['*'],['exams','依考卷'],['board','畫板'],['sources','資料來源']].map(([h,t])=>h==='*'?`<span class="amcs">AMC <a href="${idx}#contest" class="on" aria-label="AMC 8">8</a>／<a href="${m}amc" aria-label="AMC 10">10</a>／<a href="${m}amc12" aria-label="AMC 12">12</a></span><a href="../aime/index.html">AIME</a>`:`<a href="${m}${h}">${t}</a>`).join('')}</nav></div></header>`);
window.setTab=t=>{for(const a of document.querySelectorAll('#site a')){const on=a.dataset.t===t;a.classList.toggle('on',on);on?a.setAttribute('aria-current','page'):a.removeAttribute('aria-current')}document.getElementById('nav').hidden=t!=='contest'};
// 週次：學校課表全年連續編號 1–40，第 1 週 2026/8/31，第 22 週 2027/2/15
const WK=6048e5;window.CAL={WK,monday:w=>w<=21?new Date(2026,7,31+(w-1)*7):new Date(2027,1,15+(w-22)*7),md:d=>`${d.getMonth()+1}/${d.getDate()}`};
CAL.friday=w=>{const d=new Date(CAL.monday(w));d.setDate(d.getDate()+4);return d};
CAL.range=(a,b)=>`${CAL.md(CAL.monday(a))} – ${CAL.md(CAL.friday(b))}`;
CAL.week=(()=>{const t=Date.now();for(let w=40;w>=1;w--)if(t>=+CAL.monday(w))return t-CAL.monday(w)<WK?w:w===21?21.5:41;return 0})(); // 21.5 寒假、41 暑假後
})();
