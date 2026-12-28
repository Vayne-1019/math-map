// 每週進度：進度總覽（index.html）用它推考試範圍，學習站（study.html#week-G7）列出整年每一週
(()=>{const G=window.GRADES,CO=window.COURSES,H=window.HONORS,{week,range}=CAL,W=Math.floor(week);
const esc=s=>String(s??'').replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const study=(g,c)=>`study.html#${g}-${c}`,modsOf=g=>G[g].units.flatMap(u=>u.mods);
const lessonsAt=(u,w)=>{// 單元最後一週留給複習與單元考，和小考排程一致
  const L=u.mods.flatMap(m=>m[3].map(l=>[m[0],l])),n=Math.max(1,u.w[1]-u.w[0]),k=w-u.w[0],a=Math.floor(k*L.length/n),b=Math.max(a+1,Math.floor((k+1)*L.length/n));return L.slice(a,b)};
const lessonLinks=(g,u,w,s)=>lessonsAt(u,w).map(([c,l])=>`<a href="${study(g,c)}">${l[0]} ${l[2]}</a>`).join(s)||`<a href="study.html#${g}-${u.id}">複習與單元考</a>`;
function wkTable(units){const rows=[];for(let w=1;w<=40;w++){const us=units.filter(u=>w>=u.w[0]&&w<=u.w[1]);if(w===22)rows.push('<tr><td>寒假</td><td colspan="2"></td></tr>');rows.push(`<tr class="${W===w&&week===w?'on':''}"><td>${range(w,w)}</td><td>${us.map(u=>esc(u.t)).join('<br>')||'<span class="mut">公開課表沒有排</span>'}</td><td>${us.map(u=>u.at(w)).join('<br>')}</td></tr>`)}
  return `<div class="scroll"><table class="wk"><thead><tr><th>週</th><th>單元</th><th>內容</th></tr></thead><tbody>${rows.join('')}</tbody></table></div>`}
const gradeWk=g=>wkTable(G[g].units.map(u=>({w:u.w,t:u.t,at:w=>lessonLinks(g,u,w,'、')})));
const honU=g=>H[g].units.map(u=>({w:[u[1],u[2]],t:u[0].replace(/^Unit [\d–]+ (M\d+ )?/,''),at:w=>{const n=u[2]-u[1]+1,L=u[3],k=w-u[1],i=Math.floor(k*L.length/n),j=Math.max(i+1,Math.floor((k+1)*L.length/n));return L.slice(i,j).map(c=>{const m=modsOf(g).find(m=>m[0]===c),e={'反函數':'M5H','散布圖與配適直線':'M6','殘差與相關':'M6','二次迴歸':'M19H','排列與組合':'M20H','二項分布':'M20H','貝氏定理':'M20H','巴斯卡三角形':'M20H','表面積':'M18','體積':'M19'}[c];return m?`<a href="${study(g,c)}">${m[2]}</a>`:e?`<a href="${study(g,e)}">${c}</a>`:esc(c)}).join('、')}}));
const topicsAt=(u,w)=>{const L=u[3],n=u[2]-u[1]+1,k=w-u[1],i=Math.floor(k*L.length/n);return L.slice(i,Math.max(i+1,Math.floor((k+1)*L.length/n)))};
// 學習站的「每週進度」頁：年級分頁，再切換班別或課程
const courses=k=>G[k]?[[G[k].course,gradeWk(k)],...(H[k]?[['Honors',wkTable(honU(k))]]:[])]:CO[k].list.map(c=>[c.n,wkTable(c.units.map(u=>({w:[u[1],u[2]],t:u[0],at:w=>topicsAt(u,w).map(esc).join('、')})))]);
const weekPage=(k,i=0)=>{const L=courses(k),c=k==='AP'?'ct':G[k]?k.toLowerCase():'tw';return `<div class="${c}"><p class="crumb"><a href="#">← 學習站</a></p><h1>每週進度</h1><p class="mut">依康橋秀岡公開課程地圖，每位老師可能差一兩週。</p>
<div class="sub">${[...Object.keys(G),...Object.keys(CO)].map(x=>`<a href="#week-${x}"${x===k?' class="on" aria-current="page"':''}>${x==='AP'?'AP 微積分':x}</a>`).join('')}</div>${L.length>1?`<div class="sub">${L.map(([n],j)=>`<a href="#week-${k}-${j}"${j===i?' class="on"':''}>${n}</a>`).join('')}</div>`:`<p><b>${L[0][0]}</b></p>`}${(L[i]||L[0])[1]}</div>`};
window.PROGRESS={lessonsAt,lessonLinks,honU,topicsAt,weekPage};
})();
