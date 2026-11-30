from playwright.sync_api import sync_playwright
from pathlib import Path
import json
url='https://heban-demo.test/'
root=Path(__file__).resolve().parent.parent
results=[]
with sync_playwright() as p:
 browser=p.chromium.launch(headless=True,args=['--no-sandbox'])
 for w,h in [(1440,1000),(390,844),(320,700)]:
  page=browser.new_page(viewport={'width':w,'height':h},device_scale_factor=1)
  errors=[]; page.on('pageerror',lambda e: errors.append(str(e)))
  page.route('https://**/*',lambda route: route.abort())
  page.route(url,lambda route: route.fulfill(status=200,content_type='text/html',body=(root/'index.html').read_text()))
  page.set_content((root/'index.html').read_text(),wait_until='load'); page.wait_for_timeout(200)
  assert page.locator('.hot').count()==17
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth'),(w,page.evaluate('document.documentElement.scrollWidth'))
  page.locator('.hot').first.click(); assert page.locator('#point-dialog').evaluate('(e)=>e.open')
  assert 'Kontakt' in page.locator('#point-title').inner_text()
  page.locator('#next').click(); assert 'Nawigacja' in page.locator('#point-title').inner_text() or 'nawigacja' in page.locator('#point-title').inner_text()
  page.keyboard.press('Escape'); page.locator('#clean').click(); assert page.locator('.hot:visible').count()==0
  page.locator('#points').click(); page.locator('#lang').select_option('nl'); page.locator('#list').click(); assert page.locator('[data-jump]').count()==17
  page.locator('[data-jump]').last.click(); assert 'offerteformulier' in page.locator('#point-title').inner_text(); page.keyboard.press('Escape')
  page.locator('#audit').click(); assert page.locator('#info-dialog').evaluate('(e)=>e.open'); assert 'Geen Google-score' in page.locator('#info-body').inner_text(); page.keyboard.press('Escape')
  page.locator('#compare').click(); page.locator('#clean-return').click(); assert page.locator('.hot:visible').count()==0
  page.locator('[data-service="kozijnen"]').click(); assert 'Kunststof' in page.locator('#service-title').inner_text(); page.locator('#service-cta').click(); assert page.locator('#quote select').input_value()=='Kozijnen'
  page.locator('[data-color="Grafiet"]').click(); assert 'Grafiet' in page.locator('#color-label').inner_text()
  page.locator('[name="name"]').fill('Demo'); page.locator('[name="email"]').fill('demo@example.com'); page.locator('[name="postcode"]').fill('6003 DB'); page.locator('[name="message"]').fill('Test'); page.locator('#quote [type="checkbox"]').check();page.locator('#quote [type="submit"]').click();assert 'Niets is verstuurd' in page.locator('#form-status').inner_text()
  if w<760:
   page.evaluate("window.scrollTo({top:0,behavior:'instant'})");page.locator('#menu').click();assert page.locator('#mobile-menu').is_visible();page.locator('#mobile-menu a').first.click();assert not page.locator('#mobile-menu').is_visible()
  page.locator('#lang').select_option('pl'); page.locator('#points').click();page.evaluate("window.scrollTo({top:0,behavior:'instant'})");page.wait_for_timeout(500)
  if w in (1440,390):page.screenshot(path=str(root/f'heban-preview-{w}.png'),full_page=False)
  assert not errors,errors
  results.append({'viewport':f'{w}x{h}','hotspots':17,'overflow':False,'js_errors':errors,'tests':'point navigation, PL/NL, clean, compare, audit, detail modal, color selection, form simulation'+(', mobile navigation' if w<760 else ''),'external_photos':'blocked in test environment; fallback tested'})
  page.close()
 browser.close()
(root/'test-results.json').write_text(json.dumps(results,ensure_ascii=False,indent=2))
print(json.dumps(results,ensure_ascii=False,indent=2))
