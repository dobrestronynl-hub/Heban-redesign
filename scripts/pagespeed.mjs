// Node 20+. Run: node scripts/pagespeed.mjs [url]
// Optional Google API key: set PSI_API_KEY in your environment.
import {mkdir,writeFile} from 'node:fs/promises';
const target=process.argv[2]||'https://www.heban.nl/';
const parsed=new URL(target);if(!['http:','https:'].includes(parsed.protocol))throw new Error('Only HTTP/HTTPS URLs');
const dir='reports';await mkdir(dir,{recursive:true});
const stamp=new Date().toISOString().replace(/[:.]/g,'-');let failed=false;
for(const strategy of ['mobile','desktop']){
  const u=new URL('https://www.googleapis.com/pagespeedonline/v5/runPagespeed');u.searchParams.set('url',target);u.searchParams.set('strategy',strategy);
  for(const c of ['performance','accessibility','best-practices','seo'])u.searchParams.append('category',c);
  if(process.env.PSI_API_KEY)u.searchParams.set('key',process.env.PSI_API_KEY);
  try{
    const r=await fetch(u,{signal:AbortSignal.timeout(180000)});const result=await r.json();if(!r.ok||!result.lighthouseResult)throw new Error(result.error?.message||`HTTP ${r.status}, no Lighthouse result`);
    const lh=result.lighthouseResult;const summary={target,strategy,testedAt:new Date().toISOString(),scores:Object.fromEntries(Object.entries(lh.categories).map(([k,v])=>[k,typeof v.score==='number'?Math.round(v.score*100):null])),lab:{lcpMs:lh.audits['largest-contentful-paint']?.numericValue??null,cls:lh.audits['cumulative-layout-shift']?.numericValue??null,tbtMs:lh.audits['total-blocking-time']?.numericValue??null},field:result.loadingExperience??null};
    await writeFile(`${dir}/${stamp}-${strategy}.json`,JSON.stringify({summary,report:result},null,2));console.log(JSON.stringify(summary,null,2));
  }catch(e){failed=true;const error={target,strategy,status:'not_measured',error:String(e).replace(/key=[^&\s]+/g,'key=REDACTED')};await writeFile(`${dir}/${stamp}-${strategy}-error.json`,JSON.stringify(error,null,2));console.error(error);}
}
if(failed)process.exitCode=1;
