// "Who made this data?" game, used by who-made-this-data.qmd. Styles: .wm-* in themes/playful.scss.
// To add a case, add an entry to CASES: pmf is the real generator, by is the culprit (a key of WHO),
// no holds each suspect's alibi (COMMON is the fallback), and over is an optional curve to overlay instead.
{
const $=id=>document.getElementById('wm-'+id), N=1000, DETOURS='distributions/';

// Probability lists, index = value
const series=(first,step,max)=>{const a=[first];for(let k=1;k<=max;k++)a.push(a[k-1]*step(k));return a};
const poisson=l=>series(Math.exp(-l),k=>l/k,Math.ceil(l+12*Math.sqrt(l)+10));
const binomial=(n,p)=>series((1-p)**n,k=>(n-k+1)/k*p/(1-p),Math.min(n,120));
const negbin=(r,p)=>series(p**r,k=>(k-1+r)/k*(1-p),90);

const WHO={
 fish:{name:'Poisson fish',img:'distributions/stickers/fish-lambda.png',page:'poisson.html'},
 coin:{name:'Binomial coin',img:'stickers-library/coin-binomial.png',page:'binomial.html'},
 penguin:{name:'Bernoulli penguin',img:'stickers-library/penguin-bernoulli.png',page:'bernoulli.html'},
 owl:{name:'Normal owl',img:'stickers-library/owl-normal.png',page:'normal.html'},
 peacock:{name:'Log-normal peacock',img:'stickers-library/peacock-lognormal.png',page:'lognormal.html'},
 none:{name:'None of them'}
};
const BAGS={spread:'Average and variance',limit:'Highest possible value',how:'How it was collected'};

// d = the sample's numbers: avg, vr (variance), ratio, max, all already formatted
const COIN_NO=d=>`I need a fixed number of tries, and nobody set one here. And a variance (${d.vr}) about equal to the average (${d.avg}) is someone else's signature.`;
const some=(k,w)=>k===0?`no ${w}s`:`exactly ${k} ${w}${k===1?'':'s'}`;
const CASES=[
 {id:'branch',title:'Customers at the door',story:'A bank wants to know how busy one of its branches is. Someone split the day into 10-minute slots and counted how many customers walked in during each slot.',
  each:'time slots',x:'Customers per 10-minute slot',say:k=>`${some(k,'customer')} walked in`,by:'fish',pmf:poisson(3),
  limit:'No fixed limit. Any number of people could walk in.',
  how:'Someone stood at the door and counted. People arrive one at a time, at a steady pace, and don\'t influence each other.',
  no:{coin:COIN_NO,owl:'I make smooth values with decimals, spread evenly on both sides of the average. These are whole counts, and they lean to the right.',
   none:'Not so fast. One of the characters in the line-up fits this data very well.'},
  why:d=>`These are events counted in a window of time, with no upper limit. The strongest tell is the spread: a variance of ${d.vr} against an average of ${d.avg}. For a Poisson, the two should match.`,
  tell:'Counts with no limit, and variance close to the average.'},
 {id:'identity',title:'Passing the identity check',story:'New customers have to prove who they are before they can open an account. The checks run in batches, and for each batch we counted how many customers passed.',
  each:'batches',x:'Customers who passed, per batch',say:k=>`${some(k,'customer')} passed`,by:'coin',pmf:binomial(10,.7),
  limit:'10. A batch can never score higher.',
  how:'Every batch has the same number of customers. Each one either passes or fails, with the same chance.',
  no:{fish:d=>`If I had done this, the variance would be close to the average. Here it's ${d.vr} against ${d.avg}. I also don't stop dead at a maximum.`,
   owl:'Look at the right side. The bars run into a wall, and the tail only stretches left. I\'m symmetric, and I have no walls.',
   none:'Not so fast. One of the characters in the line-up fits this data very well.'},
  why:d=>`Ten tries, each a pass or a fail, and we count the passes. The data piles up against a ceiling of 10, and the variance (${d.vr}) is far below the average (${d.avg}).`,
  tell:'A hard ceiling, and variance well below the average.'},
 {id:'push',title:'Opened notifications',story:'An app sends push notifications to its users in batches. For each batch, we counted how many of the notifications were opened.',
  each:'batches',x:'Notifications opened, per batch',say:k=>`${some(k,'notification')} ${k===1?'was':'were'} opened`,by:'coin',pmf:binomial(100,.4),
  limit:'100. That\'s how many are sent in each batch.',
  how:'Each batch goes to 100 different people. Each person opens it or doesn\'t, with the same chance.',
  no:{owl:'I see why you\'d think so. With 100 tries and a 40% chance, I\'m a very good approximation. But these are whole counts between 0 and 100, so someone else made them and I just look similar.',
   fish:d=>`I look like a bell too when my average is this high. But my variance would be close to ${d.avg}, and this one is only ${d.vr}.`,
   none:'Not so fast. One of the characters in the line-up fits this data very well.'},
  why:d=>`A bell shape doesn't prove it's Normal. With enough tries, a Binomial looks like a bell too. The fixed 100 tries give it away, and so does a variance (${d.vr}) below the average (${d.avg}).`,
  tell:'Bell-shaped, but counts out of a fixed 100 tries.'},
 {id:'calls',title:'Calls to the support line',story:'A support team wants to plan its shifts. For each hour the line was open, we counted how many customers called.',
  each:'hours',x:'Calls per hour',say:k=>`${some(k,'call')} came in`,by:'fish',pmf:poisson(30),
  limit:'No fixed limit. The phone can always ring once more.',
  how:'Calls logged during comparable hours. Callers don\'t know each other, and the call rate is steady.',
  no:{owl:'Another flattering one. I\'m a decent approximation when the average is this high, but these are whole counts of events, and I make smooth values.',
   coin:COIN_NO,
   none:'Not so fast. One of the characters in the line-up fits this data very well.'},
  why:d=>`Same bell shape as a big Binomial, different culprit. There is no fixed number of tries, and the variance (${d.vr}) is close to the average (${d.avg}). A Poisson only looks lopsided when its average is small.`,
  tell:'Bell-shaped, but variance still close to the average.'},
 {id:'fraud',title:'Fraud alerts by the hour',story:'A monitoring system raises an alert whenever a payment looks like fraud. For each hour, we counted how many alerts it raised.',
  each:'hours',x:'Fraud alerts per hour',say:k=>`${some(k,'alert')} ${k===1?'was':'were'} raised`,by:'none',pmf:negbin(1.5,1/3),over:poisson(3),
  limit:'No fixed limit. Alerts can keep coming.',
  how:'Alerts counted every hour. When a fraud ring finds a way in, it tends to try many times in a row.',
  no:{fish:d=>`Someone is trying to frame me. The average of ${d.avg} looks like my work, but my variance would be about the same. This one is ${d.vr}. Far too bursty for me.`,
   coin:d=>`My variance is always below my average. Here it's ${d.vr} against ${d.avg}, so it can't be me.`,
   owl:'I\'m symmetric, and this has one long tail on the right. If I made data with this average and spread, plenty of it would be below zero.',
   peacock:'I do love a long tail on the right. But I never produce an exact zero, and this data is full of them.'},
  why:d=>`It's an impostor. The average is ${d.avg}, but the variance is ${d.vr}, about ${d.ratio} times the average. This is overdispersion: the alerts come in bursts. The real culprit is a <a href="${DETOURS}negative-binomial.html" target="_blank" rel="noopener">Negative Binomial</a>, which isn't in the line-up.`,
  tell:'Looks like a Poisson, but the variance is far above the average.'},
 {id:'twin',title:'Fraud in the payment batches',story:'A team reviews card payments in batches. For each batch, we counted how many of the payments turned out to be fraud.',
  each:'batches',x:'Fraudulent payments per batch',say:k=>`${some(k,'payment')} ${k===1?'was':'were'} fraud`,by:'coin',pmf:binomial(1000,.002),
  limit:'1,000. That\'s how many payments are in each batch.',
  how:'Every batch has the same number of payments. Each one is fraud or not, with the same very small chance.',
  no:{fish:d=>`So close! With 1,000 tries and a tiny chance, I'm almost a perfect copy, and using me here would be fine in practice. Even the variance (${d.vr}) and average (${d.avg}) can't separate us. The fixed number of payments does.`,
   owl:'I\'m symmetric. This data is squeezed against zero, with a tail on the right.',
   none:'Not so fast. One of the characters in the line-up fits this data very well.'},
  why:d=>`The histogram can't solve this one, and neither can the spread (variance ${d.vr}, average ${d.avg}). Only the way it was collected can: a fixed 1,000 tries. With many tries and a tiny chance, a Binomial and a Poisson are nearly identical.`,
  tell:'The numbers can\'t tell. The fixed number of tries can.'}
];
const COMMON={penguin:d=>`I only ever say 0 or 1. Your data goes up to ${d.max}, so I was never there.`,
 peacock:'I make amounts with decimals, like payments in euros, and I never produce an exact zero. These are whole counts.'};

const random=s=>()=>{s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
const fresh=order=>({seed:Math.random()*2**31|0,order,i:0,open:[],out:[],solved:false,last:null,pts:[]});
let S,C,D;

function sample(){
 const r=random(S.seed+S.order[S.i]*7919),h=[];
 for(let j=0;j<N;j++){let u=r(),k=0;while(k<C.pmf.length-1&&(u-=C.pmf[k])>0)k++;h[k]=(h[k]||0)+1}
 const h2=Array.from(h,x=>x||0),avg=h2.reduce((a,c,k)=>a+c*k,0)/N,vr=h2.reduce((a,c,k)=>a+c*(k-avg)**2,0)/(N-1);
 D={h:h2,avg:avg.toFixed(1),vr:vr.toFixed(1),ratio:(vr/avg).toFixed(1),max:h2.length-1};
}
const text=x=>typeof x==='function'?x(D):x;
const pic=(w,alt='')=>WHO[w].img?`<img src="${WHO[w].img}" alt="${alt}">`:'<span class="anton" aria-hidden="true">?</span>';
const HELP={spread:'How big the numbers are, and how widely they vary.',limit:'Whether the count can keep growing or has to stop somewhere.',how:'What happened behind each number.'};
const clue=b=>b==='spread'?`Average ${D.avg}, variance ${D.vr}.`:C[b];
const total=()=>S.pts.reduce((a,b)=>a+b,0);

function draw(){
 const el=$('chart'),W=el.clientWidth,H=el.clientHeight;if(!W||!C)return;
 const L=38,B=48,T=28,first=D.h.findIndex(x=>x),lo=first<8?0:first-1;
 let hi=D.max;if(C.id==='identity')hi=10;
 const model=S.solved?(C.over||C.pmf).map(p=>p*N):[];
 const top=Math.max(...D.h,...model),step=[20,50,100,200].find(s=>top/s<=4)||200;
 const x=k=>L+(k-lo+.5)*(W-L-4)/(hi-lo+1),y=v=>H-B-v/(top*1.05)*(H-B-T),w=(W-L-4)/(hi-lo+1);
 let g='';
 for(let v=0;v<=top;v+=step)g+=`<line x1="${L}" x2="${W}" y1="${y(v)}" y2="${y(v)}" stroke="#e6d9c2"/><text x="${L-6}" y="${y(v)+4}" text-anchor="end">${v}</text>`;
 const every=[1,2,5,10].find(s=>w*s>=24);
 for(let k=lo;k<=hi;k++){const c=D.h[k]||0;
  g+=`<rect x="${x(k)-w*.42}" width="${w*.84}" y="${y(c)}" height="${y(0)-y(c)}" rx="${Math.min(3,w/5)}" fill="#ff6b1a"><title>${k}: ${c} times</title></rect>`;
  if(k%every===0)g+=`<text x="${x(k)}" y="${H-29}" text-anchor="middle">${k}</text>`}
 g+=`<line x1="${L}" x2="${W}" y1="${y(0)}" y2="${y(0)}" stroke="#161310" stroke-width="3"/>`;
 if(S.solved)for(let k=lo;k<=hi;k++)g+=`<circle cx="${x(k)}" cy="${y(model[k]||0)}" r="${Math.min(6,Math.max(3.5,w*.2))}" fill="#1f4fd8" stroke="#fffaf2" stroke-width="2"/>`;
 g+=`<text x="0" y="13">How many of the 1,000 ${C.each}</text><text x="${(L+W)/2}" y="${H-5}" text-anchor="middle">${C.x}</text>`;
 el.innerHTML=g;
 el.setAttribute('aria-label',`Histogram. ${C.x}. Values from ${first} to ${D.max}, most common ${D.h.indexOf(Math.max(...D.h))}.`);
}

function render(){
 const focus=document.activeElement?.id.replace(/^wm-/,''),done=S.i>=CASES.length;
 $('game').hidden=done;$('end').hidden=!done;$('intro').hidden=done;
 $('case').textContent=done?'Cases closed':`Case ${S.i+1} of ${CASES.length}`;
 $('score').textContent=`${total()} point${total()===1?'':'s'}`;
 if(done)return finish();
 C=CASES[S.order[S.i]];sample();
 $('title').textContent=C.title;$('story').textContent=C.story;
 const peak=D.h.indexOf(Math.max(...D.h));
 $('read').textContent=`Each bar shows how often a result came up. The tallest one says that in ${D.h[peak]} of the 1,000 ${C.each}, ${C.say(peak)}.`;
 const left=2-S.open.length;
 $('budget').textContent=S.solved?'All bags are open now. Which one would have cracked it?':left?`You can open ${left===2?'two of these three':'one more'}. Choose the most useful.`:'No more bags. Time to accuse someone.';
 $('bags').innerHTML=Object.keys(BAGS).map(b=>S.solved||S.open.includes(b)?`<div class="wm-bag open">${BAGS[b]}<p>${clue(b)}</p></div>`:`<button class="wm-bag" id="wm-bag-${b}" data-bag="${b}" ${left?'':'disabled'}>${BAGS[b]}<small>${HELP[b]}</small></button>`).join('');
 $('line').innerHTML=Object.keys(WHO).map(w=>{const out=S.out.includes(w),hit=S.solved&&C.by===w;
  return `<button class="wm-sus ${out?'out':''} ${hit?'hit':''}" id="wm-sus-${w}" data-who="${w}" ${out||S.solved?'disabled':''}><span class="wm-pic">${pic(w)}</span>${out?'<span class="wm-stamp anton">Cleared</span>':hit?'<span class="wm-stamp anton">Guilty</span>':''}<span class="wm-name">${WHO[w].name}</span></button>`}).join('');
 $('key').hidden=!S.solved;
 $('keytext').textContent=C.over?'What the Poisson fish would have made with an average of 3':`What the ${WHO[C.by].name} is expected to make`;
 const p=S.pts[S.i];
 $('say').innerHTML=S.solved?`<div class="wm-card wm-verdict"><h2>${p===2?'Case solved, first try':p?'Case solved, second try':'Case solved at last'}: ${C.over?'an impostor':'the '+WHO[C.by].name}</h2><p>${text(C.why)}</p><p><a href="${DETOURS}${C.over?'poisson.html#how-to-detect-it':WHO[C.by].page}" target="_blank" rel="noopener">${C.over?'How to detect overdispersion':'Revisit this detour'}</a></p><button class="wm-go anton" id="wm-next">${S.i+1<CASES.length?'Next case':'See your results'}</button></div>`
  :S.last?`<div class="wm-card wm-bubble">${pic(S.last)}<div><h3>${S.last==='none'?'Wrong call':WHO[S.last].name+' has an alibi'}</h3><p>${text(C.no[S.last]||COMMON[S.last])}</p></div></div>`:'';
 draw();
 if(focus)($(focus)&&!$(focus).disabled?$(focus):$('next'))?.focus({preventScroll:true});
}
function finish(){
 const t=total(),max=CASES.length*2;
 $('end').innerHTML=`<div class="wm-big anton">${t} / ${max}</div><h2>${t===max?'Nothing gets past you':t>=max*.6?'Sharp detective work':'The suspects got away with a few'}</h2><p>Two points for a first-try solve, one for a second try. Here is the tell in each case:</p><ul class="wm-recap">${S.order.map((c,i)=>`<li>${pic(CASES[c].by)}<div><b>${CASES[c].title}: ${CASES[c].over?'an impostor (Negative Binomial)':WHO[CASES[c].by].name}</b>${CASES[c].tell}</div><span class="wm-pts">${S.pts[i]} / 2</span></li>`).join('')}</ul><button class="wm-go anton" id="wm-again">Play again with fresh data</button>`;
}
document.addEventListener('click',e=>{
 const b=e.target.closest('button');if(!b||b.disabled)return;
 if(b.dataset.bag){S.open.push(b.dataset.bag)}
 else if(b.dataset.who){const w=b.dataset.who;
  if(w===C.by){S.pts[S.i]=Math.max(0,2-S.out.length);S.solved=true}else{S.out.push(w);S.last=w}}
 else if(b.id==='wm-next'){S.i++;S.open=[];S.out=[];S.solved=false;S.last=null}
 else if(b.id==='wm-again'){const o=CASES.map((_,i)=>i);for(let i=o.length-1;i;i--){const j=Math.random()*(i+1)|0;[o[i],o[j]]=[o[j],o[i]]}S=fresh(o)}
 else return;
 render();
 if(b.dataset.who)$('say').scrollIntoView({block:'nearest',behavior:matchMedia('(prefers-reduced-motion:reduce)').matches?'auto':'smooth'});
 if(b.id==='wm-next'||b.id==='wm-again')document.querySelector('.wm-status').scrollIntoView({block:'start'});
});
const sizes=new ResizeObserver(()=>{if(S&&S.i<CASES.length)draw()});sizes.observe($('chart'));
S=fresh(CASES.map((_,i)=>i));render();
}
