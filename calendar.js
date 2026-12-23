const $ = id => document.getElementById(id);
const london = 'Europe/London';
const isoDay = d => d.toISOString().slice(0,10);
const at = s => new Date(s+'T12:00:00Z');
const shift = (s,n) => { const d=at(s); d.setUTCDate(d.getUTCDate()+n); return isoDay(d); };
const weekday = s => (at(s).getUTCDay()+6)%7;
const weekStart = s => shift(s,-weekday(s));
const monthStart = s => s.slice(0,7)+'-01';
const moveMonth = (s,n) => {const d=at(monthStart(s)); d.setUTCMonth(d.getUTCMonth()+n); return isoDay(d);};
const dateFormat = (options) => new Intl.DateTimeFormat('en-GB',{timeZone:'UTC',...options});
const ukDateParts = new Intl.DateTimeFormat('en-GB',{timeZone:london,year:'numeric',month:'2-digit',day:'2-digit'});
const ukTime = new Intl.DateTimeFormat('en-GB',{timeZone:london,hour:'2-digit',minute:'2-digit',hourCycle:'h23'});
function localDay(d){ const p=Object.fromEntries(ukDateParts.formatToParts(d).map(x=>[x.type,x.value])); return [p.year,p.month,p.day].join('-'); }
const today = localDay(new Date());
const valid = s => /^\d{4}-\d{2}-\d{2}$/.test(s||'') && Number.isFinite(+at(s)) && isoDay(at(s))===s;
const days = ['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday'];
const months = ['jan','feb','mar','apr','may','jun','jul','aug','sep','oct','nov','dec'];
const captions = {draft:'Draft',review:'In review',script:'Script ready',approved:'Approved',declined:'Declined',queued:'Queue record',scheduled:'Scheduled',past:'Delivery unverified',live:'Published'};
const labels = {instagram:'Instagram',facebook:'Facebook',linkedin:'LinkedIn',youtube:'YouTube',threads:'Threads',pinterest:'Pinterest',gmb:'Google Business',x:'X',tiktok:'TikTok',multi:'Multi-platform'};
const q = new URLSearchParams(typeof location==='undefined'?'':location.search);
let anchor=valid(q.get('date'))?q.get('date'):today;
let view=['week','month','agenda'].includes(q.get('view'))?q.get('view'):(typeof matchMedia!=='undefined' && matchMedia('(max-width:700px)').matches?'agenda':'week');
let events=[],warnings=[],ready=false;
function editorialDate(w,p){
  if(valid(p.publishDate)) return p.publishDate;
  if(!valid(w.weekCommencing)) return null;
  const s=String(p.day||'').trim().toLowerCase();
  const plain=days.findIndex(d=>d.toLowerCase()===s);
  if(plain>=0) return shift(w.weekCommencing,plain);
  const m=s.match(/^(?:mon|tue|wed|thu|fri|sat|sun)\w*\s+(\d{1,2})\s+([a-z]{3,})(?:\s+(\d{4}))?$/);
  const mo=m?months.indexOf(m[2].slice(0,3)):-1;
  if(mo<0) return null;
  const y=Number(w.weekCommencing.slice(0,4));
  const candidates=(m[3]?[Number(m[3])]:[y-1,y,y+1]).map(v=>[v,String(mo+1).padStart(2,'0'),String(Number(m[1])).padStart(2,'0')].join('-')).filter(valid);
  return candidates.sort((a,b)=>Math.abs(at(a)-at(w.weekCommencing))-Math.abs(at(b)-at(w.weekCommencing)))[0]||null;
}
function channelsFrom(p){
  const s=String(p.platform||'').toLowerCase();
  const matches=Object.keys(labels).filter(k=>k!=='multi' && k.length>1 && s.includes(k));
  if(/shorts/.test(s)&&!matches.includes('youtube')) matches.push('youtube');
  if(/reels/.test(s)&&!matches.includes('instagram')) matches.push('instagram');
  if(!matches.length&&p.captions&&typeof p.captions==='object'){
    const keys=Object.keys(p.captions).flatMap(k=>k==='ig-fb'?['instagram','facebook']:k).filter(k=>k in labels);
    if(keys.length) return [...new Set(keys)];
  }
  return matches.length?matches:['multi'];
}
function model(weeks,plan,queue,statuses){
  const result=[],posts=new Map(),queued=new Set();
  for(const w of weeks?.weeks||[])for(const p of w.posts||[]) if(p?.id&&p.title) {
    const date=editorialDate(w,p);
    posts.set(p.id,{...p,date,week:w.id});
  }
  for(const row of queue?.placements||[]){
    const p=posts.get(row.postId);
    if(!p||!Array.isArray(row.channels)||!Number.isFinite(Date.parse(row.when))) continue;
    const d=localDay(new Date(row.when));
    if(p.date===d && row.kind!=='story') queued.add(p.id);
    result.push({id:row.postId+row.when+row.kind,date:d,title:p.title+(row.kind==='story'?' · Story':''),format:row.kind==='story'?'Story':p.format,channels:row.channels,status:Date.parse(row.when)>Date.now()?'queued':'past',when:row.when,body:p.caption,source:'Existing publisher record; not a live delivery check.',week:p.week});
  }
  const stage={'in-review':'review','script-ready':'script',approved:'approved',declined:'declined'};
  for(const p of posts.values())if(p.date&&!queued.has(p.id))result.push({id:p.id,date:p.date,title:p.title,format:p.format,channels:channelsFrom(p),status:stage[statuses?.[p.id]||p.status]||'draft',body:p.caption,source:statuses?.[p.id]?'Shared Content Hub status; not a publishing record.':'Content Hub editorial plan; not a publishing record.',week:p.week});
  for(const p of plan?.entries||[]){
    if(!valid(p.date)||!p.title||!Array.isArray(p.channels)) continue;
    const time=Date.parse(p.when);
    const live=p.status==='live'&&Boolean(p.links?.length);
    const scheduler=p.scheduledVia==='meta-business-suite'?'Meta Business Suite':p.scheduledVia==='ayrshare'?'Ayrshare':null;
    const confirmedScheduled=p.status==='scheduled'&&Boolean(scheduler)&&
      Number.isFinite(time)&&localDay(new Date(time))===p.date;
    const status=live?'live':confirmedScheduled?(time>Date.now()?'scheduled':'past'):'draft';
    const source=live?'Native publication links.':confirmedScheduled
      ?`Scheduled in ${scheduler}; delivery not yet verified.`
      :'Original-content plan for review. No publishing time set.';
    result.push({...p,status,when:(live||confirmedScheduled)&&Number.isFinite(time)?p.when:undefined,source});
  }
  return result.sort((a,b)=>a.date.localeCompare(b.date)||String(a.when||'~').localeCompare(String(b.when||'~'))||a.title.localeCompare(b.title));
}
function node(tag,cl,txt){const e=document.createElement(tag); if(cl)e.className=cl; if(txt)e.textContent=txt; return e;}
function channelText(event){return event.channels.map(x=>labels[x]||x).join(' · ');}
function show(event){
  $('detail-title').textContent=event.title;
  $('detail-meta').textContent=[dateFormat({dateStyle:'full'}).format(at(event.date)),event.when?ukTime.format(new Date(event.when))+' UK':'Time not set',channelText(event),event.format].filter(Boolean).join(' · ');
  $('detail-status').textContent=captions[event.status]; $('detail-status').className=event.status;
  $('detail-body').textContent=[event.body,event.source].filter(Boolean).join('\n\n');
  $('detail-links').replaceChildren();
  for(const l of event.links||[]){ try{const u=new URL(l.url); if(u.protocol!=='https:') continue;const a=node('a','',l.label);a.href=u.href;a.target='_blank';a.rel='noopener noreferrer';$('detail-links').append(a);}catch{} }
  if(!$('details').open)$('details').showModal();
}
function card(e){
  const b=node('button','card '+e.status); b.type='button'; b.append(node('strong','',e.title),node('small','',[e.when?ukTime.format(new Date(e.when)):null,channelText(e),captions[e.status]].filter(Boolean).join(' · '))); b.onclick=()=>show(e); return b;
}
function draw(){
  const mon=monthStart(anchor), first=view==='month'?weekStart(mon):weekStart(anchor);
  const next=view==='month'?moveMonth(mon,1):shift(first,7);
  const end=view==='month'?shift(weekStart(shift(next,-1)),7):next;
  const short=dateFormat({day:'numeric',month:'short'}), fuller=dateFormat({day:'numeric',month:'short',year:'numeric'});
  $('period-label').textContent=view==='month'?dateFormat({month:'long',year:'numeric'}).format(at(mon)):short.format(at(first))+' – '+fuller.format(at(shift(next,-1)));
  $('jump').value=anchor;
  for(const b of document.querySelectorAll('[data-view]'))b.setAttribute('aria-pressed',String(b.dataset.view===view));
  const ch=$('channel').value, st=$('status').value, term=$('search').value.trim().toLowerCase();
  const relevant=events.filter(x=>x.date>=first&&x.date<end&&(!ch||x.channels.includes(ch))&&(!st||x.status===st)&&(!term||x.title.toLowerCase().includes(term)));
  const count=relevant.filter(x=>view!=='month'||(x.date>=mon&&x.date<next)).length;
  $('count').textContent=ready?count+' '+(count===1?'entry':'entries')+' · UK time':'Loading calendar…';
  const grid=node('div',view==='agenda'?'agenda':'calendar-grid');
  if(view!=='agenda') days.forEach(d=>grid.append(node('div','weekday',d.slice(0,3))));
  for(let d=first;d<end;d=shift(d,1)){
    const items=relevant.filter(x=>x.date===d);
    if(view==='agenda'&&!items.length)continue;
    const isOutside=view==='month'&&(d<mon||d>=next);
    const cell=node('section','day'+(d===today?' today':'')+(isOutside?' outside':''));
    cell.dataset.empty=String(!items.length);
    const t=node('time');t.dateTime=d;
    const full=dateFormat({weekday:'short',day:'numeric',month:'short'}).format(at(d));
    t.setAttribute('aria-label',full);
    if(view==='agenda')t.textContent=full;else t.append(node('span','short-date',String(Number(d.slice(-2)))),node('span','mobile-date',full));
    if(d===today)t.setAttribute('aria-current','date');
    const list=node('div','cards');items.forEach(x=>list.append(card(x)));
    cell.append(t,list);grid.append(cell);
  }
  $('events').replaceChildren(grid);
  if(ready&&!count)$('events').append(node('p','empty','No entries match this date range and filters.'));
  const url=new URL(location.href);url.searchParams.set('date',anchor);url.searchParams.set('view',view);
  history.replaceState(null,'',url);
}
async function read(url){const r=await fetch(url,{cache:'no-store'}); if(!r.ok)throw Error(String(r.status));return r.json();}
async function init(){
  const scheduledKey=document.querySelector('.legend .key.scheduled');
  if(scheduledKey)scheduledKey.textContent=captions.scheduled;
  Object.entries(labels).forEach(([k,v])=>{$('channel').append(new Option(v,k));});
  Object.entries(captions).forEach(([k,v])=>{$('status').append(new Option(v,k));});
  function step(n){anchor=view==='month'?moveMonth(anchor,n):shift(anchor,n*7);draw();}
  $('prev').onclick=()=>step(-1);$('next').onclick=()=>step(1);$('today').onclick=()=>{anchor=today;draw();};
  $('jump').onchange=()=>{if(valid($('jump').value)){anchor=$('jump').value;draw();}};
  $('search').oninput=draw;$('channel').onchange=draw;$('status').onchange=draw;
  document.querySelectorAll('[data-view]').forEach(b=>b.onclick=()=>{view=b.dataset.view;draw();});
  draw();
  const [w,p,q,s]=await Promise.all([
    ['data/weeks.json','Weekly Graphics could not be loaded.'],['data/calendar-plan.json','The original-content plan could not be loaded.'],['data/calendar-queue.json','The publisher record is unavailable.'],['/api/statuses','Shared review status is unavailable; showing the saved plan.']
  ].map(([url,msg])=>read(url).catch(()=>{warnings.push(msg);return null;})));
  events=model(w,p,q,s);ready=true;
  if(warnings.length){$('warning').textContent=warnings.join(' ');$('warning').hidden=false;}
  draw();
}
if(typeof document!=='undefined')init();
export {editorialDate,model,weekStart,localDay,shift};
