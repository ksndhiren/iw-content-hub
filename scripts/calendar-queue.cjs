const fs=require('node:fs');
const [file,output]=process.argv.slice(2);
const placements=new Map();
if (fs.existsSync(file)) {
  for (const [key,v] of Object.entries(JSON.parse(fs.readFileSync(file,'utf8')))) {
    const [postId,channel,kind,...rest]=key.split(':');
    if(rest.length || !/^[a-z0-9_.-]{1,150}$/i.test(postId) || !['instagram','facebook','linkedin','youtube','threads','pinterest','gmb','x','tiktok'].includes(channel) || (kind&&kind!=='story')) continue;
    if(typeof v?.scheduleDate!=='string'||!/^\d{4}-\d{2}-\d{2}T.*(?:Z|[+-]\d\d:\d\d)$/.test(v.scheduleDate)||!Number.isFinite(Date.parse(v.scheduleDate)))continue;
    const when=new Date(v.scheduleDate).toISOString(), id=[postId,when,kind].join('|');
    if(!placements.has(id))placements.set(id,{postId,when,kind:kind||'feed',channels:[]});
    const row=placements.get(id);
    if(!row.channels.includes(channel)) row.channels.push(channel);
  }
}
fs.writeFileSync(output,JSON.stringify({sourceAvailable:fs.existsSync(file),placements:[...placements.values()]}));
