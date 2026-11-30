"""Local demo smoke test. Install playwright and Chromium before running.
External photographs are blocked; local CSS/JS/logo are inlined for isolated tests.
"""
from pathlib import Path
from playwright.sync_api import sync_playwright
from urllib.parse import urlsplit, unquote, parse_qs
from bs4 import BeautifulSoup
import base64, json, re, shutil, os
ROOT=Path(__file__).resolve().parent.parent
PAGES=sorted(ROOT.rglob('index.html'))
CSS=(ROOT/'assets/site.css').read_text(); JS=(ROOT/'assets/site.js').read_text(); LOGO='data:image/png;base64,'+base64.b64encode((ROOT/'assets/heban-logo.png').read_bytes()).decode()
HOME=(ROOT/'index.html').read_text()
OPTIONS={x.get('value',x.text) for x in BeautifulSoup(HOME,'html.parser').select('#quote select option')}
for path in PAGES:
 soup=BeautifulSoup(path.read_text(),'html.parser')
 assert len(soup.select('h1'))==1
 for el in soup.select('a[href],img[src],link[href],script[src]'):
  url=el.get('href') or el.get('src');u=urlsplit(url)
  if u.scheme or u.netloc or not u.path:continue
  assert (path.parent/unquote(u.path)).exists(),(path,url)
  q=parse_qs(u.query)
  if 'dienst' in q:assert q['dienst'][0] in OPTIONS,(path,url)

def inline(path):
 h=path.read_text();h=re.sub(r'<link rel="stylesheet" href="(?:\.\./)?assets/site.css">',lambda m:'<style>'+CSS+'</style>',h);h=re.sub(r'<script src="(?:\.\./)?assets/site.js" defer></script>','',h);h=re.sub(r'src="(?:\.\./)?assets/heban-logo.png"',lambda m:'src="'+LOGO+'"',h);return h.replace('</body>','<script>'+JS+'</script></body>')

results=[]
with sync_playwright() as p:
 executable=os.environ.get('CHROMIUM_PATH') or shutil.which('chromium')
 args={'headless':True,'args':['--no-sandbox','--disable-dev-shm-usage']}
 if executable:args['executable_path']=executable
 browser=p.chromium.launch(**args)
 for w,h in [(1440,1000),(390,844),(320,700)]:
  page=browser.new_page(viewport={'width':w,'height':h},device_scale_factor=1,reduced_motion='reduce');page.set_default_timeout(4000);errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
  page.route('https://**/*',lambda r:r.abort())
  page.set_content(inline(ROOT/'index.html'),wait_until='domcontentloaded');page.wait_for_function('document.querySelectorAll(".hot").length===17');page.wait_for_function('document.querySelector(".brand-logo").naturalWidth===200')
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth'),('home overflow',w)
  assert page.locator('.service-icon').count()==10
  page.locator('.hot').first.click();assert 'Kontakt' in page.locator('#point-title').inner_text();page.locator('#next').click();assert 'nawigacja' in page.locator('#point-title').inner_text();page.keyboard.press('Escape')
  page.locator('#clean').click();assert page.locator('.hot:visible').count()==0;page.locator('#points').click();page.locator('#lang').select_option('nl');page.locator('#list').click();assert page.locator('[data-jump]').count()==17;page.locator('[data-jump]').last.click();assert 'offerteformulier' in page.locator('#point-title').inner_text();page.keyboard.press('Escape')
  page.locator('#audit').click();assert 'Geen Google-score' in page.locator('#info-body').inner_text();page.keyboard.press('Escape');page.locator('#compare').click();page.locator('#clean-return').click();assert page.locator('.hot:visible').count()==0
  services=['stukadoor','schilder','timmer','afbouw','kozijnen','composiet','vloeren','panelen','platen','installatie']
  for key in services:
   if key in services[-4:] and not page.locator('details.more').evaluate('(e)=>e.open'):page.locator('details.more summary').click()
   page.locator(f'[data-service="{key}"]').click();link=page.locator('#service-body a').filter(has_text='volledige nieuwe pagina');assert link.count()==1,('missing detail link',key);assert (ROOT/link.get_attribute('href')).exists();page.keyboard.press('Escape')
  page.locator('[data-service="kozijnen"]').click();page.locator('#service-cta').click();assert page.locator('#quote select').input_value()=='Kozijnen'
  page.locator('[data-color="Grafiet"]').click();assert 'Grafiet' in page.locator('#color-label').inner_text()
  page.locator('[name="name"]').fill('Demo');page.locator('[name="email"]').fill('demo@example.com');page.locator('[name="postcode"]').fill('6003 DB');page.locator('[name="message"]').fill('Test');page.locator('#quote [type="checkbox"]').check();page.locator('#quote [type="submit"]').click();assert 'Niets is verstuurd' in page.locator('#form-status').inner_text()
  if w<760:
   page.evaluate('window.scrollTo(0,0)');page.locator('#menu').click();assert page.locator('#mobile-menu').is_visible();page.locator('#mobile-menu a').first.click();assert not page.locator('#mobile-menu').is_visible()
  page.evaluate('window.scrollTo(0,0)');page.screenshot(path=str(ROOT.parent/f'heban-final-preview-{w}.png'))
  for path in PAGES:
   if path==ROOT/'index.html':continue
   page.set_content(inline(path),wait_until='domcontentloaded');page.wait_for_function('document.querySelector(".brand-logo").naturalWidth===200');assert page.evaluate('document.documentElement.scrollWidth<=innerWidth'),('detail overflow',w,path)
   assert page.locator('.detail-title .service-icon').count()==1
  assert not errors,errors;results.append({'viewport':f'{w}x{h}','pages_tested':len(PAGES),'hotspots':17,'service_icons':10,'overflow':False,'js_errors':errors,'tests':'local HTML/CSS/logo/JS, service links and CTA query values (static), modals, PL/NL, clean, compare, audit, color selection, form simulation'+(', mobile menu' if w<760 else ''),'external_photos':'blocked; not tested'});print('PASS',w,flush=True);page.close()
 page=browser.new_page(viewport={'width':1440,'height':1000});page.route('https://**/*',lambda r:r.abort());page.set_content(inline(ROOT/'index.html'),wait_until='domcontentloaded');page.wait_for_function('getComputedStyle(document.querySelector(".hero h1")).animationName==="copyEnter"');page.locator('#diensten .intro').scroll_into_view_if_needed();page.wait_for_function('document.querySelector("#diensten .intro").classList.contains("site-revealed")',timeout=5000);print('PASS animation and scroll reveal',flush=True);browser.close()
(ROOT/'test-results.json').write_text(json.dumps(results,ensure_ascii=False,indent=2)+'\n');print('PASS',len(results)*len(PAGES),'page-viewport combinations')
