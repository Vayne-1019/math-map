// 週次共用函式：進度總覽（index.html）用它推考試範圍，兩頁都用它在章節旁標 W 幾
(()=>{const G=window.GRADES,CO=window.COURSES,H=window.HONORS;
const esc=s=>String(s??'').replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
// 章節名：英文為主，中文小字附在下面
const duo=(en,zh)=>`<span class="duo"><span lang="en">${esc(en)}</span><small>${esc(zh)}</small></span>`;
const EX={M5H:'Inverse Functions',M6:'Fit Linear Functions to Data',M19H:'Quadratic Regression',M20H:'Permutations, Combinations and Binomial Distribution',M18:'Surface Area',M19:'Volume'};
const study=(g,c)=>`study.html#${g}-${c}`,modsOf=g=>G[g].units.flatMap(u=>u.mods);
const cur=(u,w)=>!u.skip&&w>=(u.pace?Math.min(...Object.values(u.pace).map(p=>p[0])):u.w[0])&&w<(u.rev||u.w[1])+1; // 現在是否在上（或複習）這個單元
const lessonsAt=(u,w)=>{if(u.pace)return u.mods.flatMap(m=>{const p=u.pace[m[0]],n=p[1]-p[0]+1,k=w-p[0],L=m[3];return k<0||k>=n?[]:L.slice(Math.floor(k*L.length/n),Math.floor((k+1)*L.length/n)).map(l=>[m[0],l])});
  // 單元最後一週留給複習與單元考，和小考排程一致
  const L=u.mods.flatMap(m=>m[3].map(l=>[m[0],l])),n=Math.max(1,u.w[1]-u.w[0]),k=w-u.w[0],a=Math.floor(k*L.length/n),b=Math.max(a+1,Math.floor((k+1)*L.length/n));return L.slice(a,b)};
const lessonLinks=(g,u,w,s)=>lessonsAt(u,w).map(([c,l])=>`<a href="${study(g,c)}">${duo(l[0]+' '+l[1],l[2])}</a>`).join(s)||`<a href="study.html#${g}-${u.id}">複習與單元考</a>`;
const honU=g=>H[g].units.map(u=>({w:[u[1],u[2]],t:u[0].replace(/^Unit [\d–]+ (M\d+ )?/,''),at:w=>{const n=u[2]-u[1]+1,L=u[3],k=w-u[1],i=Math.floor(k*L.length/n),j=Math.max(i+1,Math.floor((k+1)*L.length/n));return L.slice(i,j).map(c=>{const m=modsOf(g).find(m=>m[0]===c),e={'反函數':'M5H','散布圖與配適直線':'M6','殘差與相關':'M6','二次迴歸':'M19H','排列與組合':'M20H','二項分布':'M20H','貝氏定理':'M20H','巴斯卡三角形':'M20H','表面積':'M18','體積':'M19'}[c];return m?`<a href="${study(g,c)}">${duo(m[1],m[2])}</a>`:e?`<a href="${study(g,e)}">${duo(EX[e],c)}</a>`:esc(c)}).join('、')}}));
const topicsAt=(u,w)=>{const L=u[3],n=u[2]-u[1]+1,k=w-u[1],i=Math.floor(k*L.length/n);return L.slice(i,Math.max(i+1,Math.floor((k+1)*L.length/n)))};
// 章節 → 第幾週到第幾週；hon 為真時用 Honors 班的順序
const ALIAS={'反函數':'M5H','散布圖與配適直線':'M6','殘差與相關':'M6','二次迴歸':'M19H','排列與組合':'M20H','二項分布':'M20H','貝氏定理':'M20H','巴斯卡三角形':'M20H','表面積':'M18','體積':'M19'};
const weeks=(g,hon)=>{const o={},put=(c,w)=>{o[c]=o[c]?[Math.min(o[c][0],w),Math.max(o[c][1],w)]:[w,w]};
  if(hon){for(const u of H[g]?.units||[])for(let w=u[1];w<=u[2];w++)for(const x of topicsAt(u,w)){put(x,w);if(ALIAS[x])put(ALIAS[x],w)}}
  else for(const u of G[g].units)for(let w=u.w[0];w<=u.w[1];w++)for(const [c] of lessonsAt(u,w))put(c,w);
  return o};
const wtag=w=>w?`W${w[0]}${w[1]>w[0]?"–\u2060"+w[1]:""}`:"";
window.PROGRESS={duo,cur,lessonsAt,lessonLinks,honU,topicsAt,weeks,wtag,ALIAS};
})();
