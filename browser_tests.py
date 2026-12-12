#!/usr/bin/env python3
"""Browser tests (needs: pip install playwright && playwright install chromium; site served at http://localhost:8123). Run: python3 browser_tests.py"""
import os,sys,glob,re
from playwright.sync_api import sync_playwright
B='http://localhost:8123/';R=os.path.dirname(os.path.abspath(__file__))
pages=sorted(os.path.relpath(f,R) for f in glob.glob(R+'/**/*.html',recursive=True))
fails=[];ok=lambda c,m:(print('ok  ' if c else 'FAIL',m),None if c else fails.append(m))
def route(r):
    u=r.request.url
    (r.continue_() if u.startswith(B) else r.abort())
with sync_playwright() as p:
    br=p.chromium.launch()
    for w,h in [(360,740),(390,844),(430,932),(768,1024),(1280,800),(1440,900)]:
        ctx=br.new_context(viewport={'width':w,'height':h});errs=[]
        pg=ctx.new_page();pg.route('**/*',route);pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.on('console',lambda m:errs.append(m.text) if m.type=='error' and 'ERR_FAILED' not in m.text and 'net::' not in m.text else None)
        over=[]
        for f in pages:
            pg.goto(B+f);pg.wait_for_load_state('load')
            sw=pg.evaluate('document.documentElement.scrollWidth')
            if sw>w+1:over.append((f,sw))
        ok(not over,f'{w}px: no horizontal overflow on {len(pages)} pages {over[:3]}')
        ok(not errs,f'{w}px: no JS/console errors {errs[:2]}')
        if w in(360,1280):
            for f in ['index.html','contact.html','services/cabg-bypass-surgery.html']:
                pg.goto(B+f);pg.screenshot(path=f'/tmp/shot-{w}-{f.replace("/","_")}.png')
        ctx.close()
    # interactions at mobile
    ctx=br.new_context(viewport={'width':390,'height':844});pg=ctx.new_page();pg.route('**/*',route)
    pg.goto(B+'index.html');vis=lambda s:pg.is_visible(s)
    ok(not vis('#nav'),'mobile nav hidden by default');pg.click('#ham');ok(vis('#nav'),'hamburger opens nav');pg.keyboard.press('Escape');ok(not vis('#nav'),'Escape closes nav')
    ok(vis('.sticky'),'sticky call/WhatsApp/book bar visible on mobile')
    # form
    pg.goto(B+'contact.html');opened=[]
    pg.evaluate("window.__o=[];window.open=function(u){window.__o.push(u);return null};0")
    pg.click('#appt-send');ok(pg.inner_text('#f-name-err')!='' and pg.inner_text('#f-phone-err')!='','empty form shows errors')
    pg.fill('#f-name','Test Patient');pg.fill('#f-phone','12345');pg.click('#appt-send');ok('valid' in pg.inner_text('#f-phone-err'),'bad mobile rejected')
    pg.fill('#f-phone','+91 98765 43210');pg.fill('#f-email','bad');pg.click('#appt-send');ok(pg.inner_text('#f-email-err')!='','bad email rejected')
    pg.fill('#f-email','');pg.fill('#f-date','2020-01-01');pg.click('#appt-send');ok('future' in pg.inner_text('#f-date-err'),'past date rejected')
    pg.fill('#f-date','2030-01-01');pg.click('#appt-send');ok('within' in pg.inner_text('#f-date-err'),'date too far ahead rejected')
    import datetime;d=(datetime.date.today()+datetime.timedelta(days=5)).isoformat();pg.fill('#f-date',d)
    pg.click('#appt-send');ok('consent' in pg.inner_text('#f-consent-err'),'consent required')
    pg.check('#f-consent');pg.select_option('#f-svc','CABG / Bypass Surgery')
    pg.click('#appt-send');o=pg.evaluate('window.__o')
    ok(len(o)==1 and 'wa.me/917032077766' in o[0] and '9876543210' in o[0] and 'CABG' in o[0],'WhatsApp fallback opens with prefilled details')
    ok('not a confirmed appointment' in pg.inner_text('#appt-status'),'success text does not claim confirmation')
    pg.click('#appt-send');ok('already sent' in pg.inner_text('#appt-status') and len(pg.evaluate('window.__o'))==1,'duplicate submission blocked')
    # honeypot
    pg.goto(B+'contact.html');pg.evaluate("window.__o=[];window.open=function(u){window.__o.push(u)};0")
    pg.fill('#f-name','Bot');pg.fill('#f-phone','9876543210');pg.check('#f-consent');pg.evaluate("document.getElementById('f-web').value='x'");pg.click('#appt-send');ok(pg.evaluate('window.__o.length')==0,'honeypot blocks bots')
    # endpoint mode (mocked service, only to test client logic)
    pg2=ctx.new_page();posts=[]
    def r2(r):
        u=r.request.url
        if 'forms.test' in u:posts.append(r.request.post_data);r.fulfill(status=200,body='{}',content_type='application/json')
        else:route(r)
    pg2.route('**/*',r2);pg2.add_init_script("window.__cfg=1");pg2.goto(B+'contact.html');pg2.evaluate("LIBERTY_CONFIG.formEndpoint='https://forms.test/x'")
    pg2.fill('#f-name','Endpoint User');pg2.fill('#f-phone','9876543210');pg2.check('#f-consent');pg2.click('#appt-send');pg2.wait_for_selector('#appt-status.ok')
    ok(len(posts)==1 and 'LHC-' in posts[0] and 'Endpoint User' in posts[0],'endpoint mode posts JSON with reference');ok('not a confirmed appointment' in pg2.inner_text('#appt-status'),'endpoint success is not a confirmation')
    pg3=ctx.new_page()
    def r3(r):
        u=r.request.url
        r.fulfill(status=500,body='x') if 'forms.test' in u else route(r)
    pg3.route('**/*',r3);pg3.goto(B+'contact.html');pg3.evaluate("LIBERTY_CONFIG.formEndpoint='https://forms.test/x'")
    pg3.fill('#f-name','Fail User');pg3.fill('#f-phone','9876543210');pg3.check('#f-consent');pg3.click('#appt-send');pg3.wait_for_selector('#appt-status.bad');ok('could not be sent' in pg3.inner_text('#appt-status'),'server failure shows understandable error')
    # awareness filter + lightbox
    pg.goto(B+'awareness/index.html');ok(pg.locator('[data-article]:visible').count()==3,'3 articles listed')
    pg.fill('#aw-search','ozempic');ok(pg.locator('[data-article]:visible').count()==1,'search filters articles')
    pg.fill('#aw-search','zzzz');ok(pg.is_visible('#aw-empty'),'empty state shown');pg.fill('#aw-search','');pg.select_option('#aw-cat','Vascular');ok(pg.locator('[data-article]:visible').count()==1,'category filter works')
    pg.goto(B+'awareness/pvd-leg-pain-while-walking.html');pg.click('.poster');pg.wait_for_selector('#lb.open img',state='visible',timeout=3000);ok(pg.is_visible('#lb img'),'poster lightbox opens');pg.keyboard.press('Escape');ok(not pg.is_visible('#lb'),'lightbox closes on Escape')
    ctx.close();br.close()
print('\n',len(fails),'failures');sys.exit(1 if fails else 0)
