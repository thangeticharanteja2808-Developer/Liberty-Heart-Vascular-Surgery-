#!/usr/bin/env python3
"""Static site generator for Liberty Heart & Vascular Surgery Hospital.
Run:  python3 build.py   -> writes HTML pages, sitemap.xml and robots.txt next to this file.
Edit content in this file, rebuild, redeploy. No dependencies beyond Python 3."""
import os, json, html
from datetime import date

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = 'https://libertyheartsurgery.com'
NAME = 'Liberty Heart & Vascular Surgery Hospital'
DOC = 'Dr. Hemachandra Tokala'
P1, P1T = '+91 70320 77766', '+917032077766'
P2, P2T = '+91 94913 11506', '+919491311506'
EMAIL = 'hemachandra.t@gmail.com'
WA = 'https://wa.me/917032077766'
ADDR = '5-5-345/A, Sarojini Devi Layout, Near Sneha Hospital, S.D. Road, Tirupati, Andhra Pradesh, India'
MAPQ = 'Liberty+Heart+%26+Vascular+Surgery+Hospital+SD+Road+Tirupati+Andhra+Pradesh'
TODAY = '2026-12-12'
PUBLISHED = 'December 2026'
# Shown on awareness/service pages until the hospital's clinical reviewer signs off. Set to '' to hide.
REVIEW_NOTE = 'Clinical review by the treating surgeon is pending. This page is for general education only.'
esc = html.escape
pages = []  # (path, priority)

SERVICES = [
 dict(slug='open-heart-surgery', title='Open Heart Surgery', img='svc-open-heart', cat='Cardiac',
  short='Surgery on the heart for conditions such as coronary and valve disease.',
  meta='Open heart surgery consultation in Tirupati with cardiothoracic surgeon Dr. Hemachandra Tokala. Know when a surgical opinion is advised.',
  intro='Open heart surgery is an operation on the heart carried out through the chest. Some operations use a heart-lung machine. Many heart conditions are treated with medicines or other procedures, so the first step is an assessment of your symptoms and test reports to see whether surgery is advisable at all.',
  cond=['Coronary artery disease (blocked heart arteries)','Heart valve disease','Conditions of the main artery of the heart (aorta)','Heart problems found on ECG, echo or angiography that need a surgical opinion'],
  signs=['Chest pain, pressure or tightness, especially on effort','Breathlessness at rest or on light activity','Unusual tiredness or reduced ability to walk','Palpitations, dizziness or fainting','Swelling of the feet'],
  appr=['Review of your symptoms, ECG, echo and angiography reports','Discussion of options, including medicines and non-surgical procedures','Surgery only where it is advised for your condition, with the plan explained in advance','Follow-up and recovery guidance'],
  faq=[('Does everyone with a heart problem need surgery?','No. Many people are managed with medicines, lifestyle changes or procedures done by a cardiologist. A surgeon is consulted when surgery may be one of the options.'),('What should I bring to the first consultation?','Bring all previous reports and scans (ECG, echo, angiogram, blood tests), your current medicine list and a photo ID. A family member can come with you.')],
  rel=['cabg-bypass-surgery','valve-repair-replacement','aneurysm-repair']),
 dict(slug='cabg-bypass-surgery', title='CABG / Bypass Surgery', img='svc-cabg', cat='Cardiac',
  short='Coronary artery bypass grafting for selected patients with blocked heart arteries.',
  meta='CABG (bypass) surgery consultation in Tirupati with Dr. Hemachandra Tokala, cardiothoracic surgeon. Learn when bypass may be discussed.',
  intro='Coronary artery bypass grafting (CABG) creates new routes for blood to reach the heart muscle by using blood vessels taken from another part of the body, going around blocked coronary arteries. It is one of several options for coronary artery disease, and the right choice depends on your angiogram, other health conditions and your preferences.',
  cond=['Blockages in more than one coronary artery','Blockage in the left main coronary artery','Coronary disease together with diabetes or reduced heart pumping','Blockages found on angiography where a surgical opinion has been advised'],
  signs=['Chest pain or pressure on effort that eases with rest','Breathlessness on walking or climbing stairs','A previous heart attack','Pain spreading to the arm, jaw or back'],
  appr=['Review of the angiogram and reports','Explanation of medicines, stenting (done by interventional cardiologists) and bypass, so you can decide with your family','If bypass is advised, planning for surgery and recovery','Follow-up and risk-factor control after surgery'],
  faq=[('Is bypass better than a stent?','Neither is better for everyone. It depends on how many arteries are blocked, where, and on your other health conditions. The surgeon and cardiologist look at your angiogram to advise.'),('How should I prepare for the consultation?','Bring the angiogram films or report, ECG, echo and a list of your medicines. Do not stop any medicine unless your doctor tells you to.')],
  rel=['open-heart-surgery','valve-repair-replacement','vascular-emergencies']),
 dict(slug='valve-repair-replacement', title='Valve Repair and Replacement', img='svc-valve', cat='Cardiac',
  short='Evaluation and surgery for narrowed or leaking heart valves.',
  meta='Heart valve repair and replacement consultation in Tirupati with cardiothoracic surgeon Dr. Hemachandra Tokala.',
  intro='Heart valves keep blood flowing in one direction. A valve can become narrow (stenosis) or leak (regurgitation), including after rheumatic fever. When medicines are no longer enough, surgery to repair or replace the valve may be discussed. Many valve problems only need regular monitoring with echo tests.',
  cond=['Narrowing of the aortic or mitral valve','Leaking of the aortic or mitral valve','Rheumatic heart valve disease','Valve problems affecting heart size or pumping on echo'],
  signs=['Breathlessness, especially lying flat or on effort','Tiredness and reduced stamina','Swelling of the feet or ankles','Chest pain, palpitations or fainting'],
  appr=['Review of echo and other reports','Monitoring and medicines where surgery is not yet needed','Where possible, discussion of repair; where needed, valve replacement','Explanation of long-term follow-up, including any blood-thinning medicines for your valve type'],
  faq=[('Can my valve be repaired instead of replaced?','Sometimes. It depends on which valve is affected and how it is damaged. This is decided after reviewing your echo and examining you.'),('What are mechanical and tissue valves?','A mechanical valve is man-made and lasts long but needs lifelong blood-thinning medicine. A tissue valve is made from animal tissue and may need replacing later. Your doctor will explain which suits you.')],
  rel=['open-heart-surgery','cabg-bypass-surgery','aneurysm-repair']),
 dict(slug='chest-lung-surgery', title='Chest and Lung Surgery', img='svc-chest-lung', cat='Chest',
  short='Surgical opinion for conditions of the lungs, pleura and chest wall.',
  meta='Chest and lung surgery consultation in Tirupati with thoracic surgeon Dr. Hemachandra Tokala. Learn when to seek a surgical opinion.',
  intro='Thoracic (chest) surgery covers conditions of the lungs, the lining around them (pleura), the chest wall and the space between the lungs. Many chest problems need medicines or drainage rather than major surgery. A surgeon is consulted when imaging or the treating doctor suggests an operation may help.',
  cond=['Fluid or pus collected around the lung','Collapsed lung (air around the lung)','Lung lumps or nodules that need evaluation','Masses in the chest wall or between the lungs','Complications of chest infection such as tuberculosis','Chest injuries'],
  signs=['Cough that lasts more than three weeks','Coughing up blood','Chest pain that worsens on breathing','Breathlessness or noisy breathing','Unexplained weight loss with chest symptoms'],
  appr=['Review of chest X-ray, CT scan and other reports','Decision on whether drainage, a procedure or an operation is appropriate','Plan and recovery guidance. Please call to confirm which procedures are currently available.'],
  faq=[('I have a lung nodule. Does it mean cancer?','Not necessarily. Many nodules are not cancer, but they need proper evaluation. Bring your CT scan and reports for an opinion.'),('Is coughing blood an emergency?','Heavy bleeding or sudden severe breathlessness is an emergency: call 108 or go to the nearest emergency department. Smaller amounts still need prompt medical review.')],
  rel=['open-heart-surgery','vascular-emergencies']),
 dict(slug='varicose-veins-treatment', title='Varicose Veins Treatment', img='svc-varicose', cat='Vascular',
  short='Assessment and treatment of enlarged, twisted leg veins.',
  meta='Varicose veins treatment consultation in Tirupati with vascular surgeon Dr. Hemachandra Tokala.',
  intro='Varicose veins are enlarged, twisted veins, usually in the legs, caused by weak vein valves. They can be only a cosmetic concern, but in some people they cause pain, swelling, skin changes or ulcers. Treatment depends on a leg vein ultrasound and your symptoms.',
  cond=['Varicose veins','Chronic venous insufficiency (poor return of blood from the legs)','Leg swelling and skin darkening','Venous ulcers near the ankle'],
  signs=['Visible bulging or twisted veins','Aching, heaviness or cramps in the legs, worse at day end','Swelling around the ankles','Itching or darkening of skin','A wound near the ankle that is slow to heal'],
  appr=['Examination and a leg vein (duplex) ultrasound','Compression stockings, leg elevation and lifestyle advice','Procedures to close or remove the affected vein where appropriate. Please call to confirm which procedures are currently available.','Follow-up to check healing'],
  faq=[('Are varicose veins only a cosmetic problem?','Not always. Without treatment some people develop skin changes or ulcers. Symptoms and the scan show whether treatment is advisable.'),('Can varicose veins come back?','New varicose veins can develop over time. Your doctor will explain what to expect for your case.')],
  rel=['av-fistula-surgery','aneurysm-repair','vascular-emergencies']),
 dict(slug='av-fistula-surgery', title='AV Fistula Surgery', img='svc-av-fistula', cat='Vascular',
  short='Creating and maintaining a dialysis access for kidney patients.',
  meta='AV fistula surgery consultation in Tirupati for dialysis access with vascular surgeon Dr. Hemachandra Tokala.',
  intro='An arteriovenous (AV) fistula is a surgical connection between an artery and a vein, usually in the arm. It makes the vein stronger so it can be used for haemodialysis. Planning is best done together with your kidney doctor (nephrologist), ideally before dialysis becomes urgent.',
  cond=['Kidney failure needing, or likely to need, dialysis','A fistula that has not matured or cannot be used','A blocked or narrowed fistula','Swelling or enlargement of a fistula'],
  signs=['Loss of the buzzing feel (thrill) over the fistula','Pain, redness or swelling over the fistula','Bleeding from the needle site that is hard to stop','A cold, pale or painful hand on the fistula side'],
  appr=['Arm vein assessment, usually with ultrasound','Timing and planning together with your nephrologist','Creation of the fistula, or revision of a problem fistula','Advice on protecting the fistula arm'],
  faq=[('How long before a fistula can be used?','It varies from person to person, often several weeks to a few months. Your team will check the fistula before dialysis needles are used.'),('How do I protect my fistula arm?','Avoid blood pressure checks, injections and tight clothing or watches on that arm, except for dialysis. Ask your dialysis team for specific advice.')],
  rel=['varicose-veins-treatment','vascular-emergencies']),
 dict(slug='aneurysm-repair', title='Aneurysm Repair', img='svc-aneurysm', cat='Vascular',
  short='Evaluation and repair of bulging, weakened arteries.',
  meta='Aneurysm evaluation and repair consultation in Tirupati with cardiothoracic and vascular surgeon Dr. Hemachandra Tokala.',
  intro='An aneurysm is a bulge in the wall of an artery. It can occur in the aorta (in the chest or abdomen) or in arteries of the limbs. Many aneurysms cause no symptoms and are found on a scan done for another reason. Whether to watch or repair depends mainly on size, growth and symptoms.',
  cond=['Abdominal aortic aneurysm','Thoracic (chest) aortic aneurysm','Aneurysms of arteries in the leg or arm','Aneurysm found incidentally on ultrasound or CT'],
  signs=['A pulsating lump in the abdomen','Ongoing back, abdominal or chest pain','Often no symptoms at all','Sudden, severe, tearing chest, back or abdominal pain is an emergency: call 108 immediately'],
  appr=['Review of ultrasound or CT scans','Regular scans and blood pressure control for smaller aneurysms','Open or endovascular repair where it is advised. Please call to confirm which procedures are currently available.','Follow-up scans after treatment'],
  faq=[('Does every aneurysm need surgery?','No. Small aneurysms are often just monitored. Repair is considered when the aneurysm is large, growing fast or causing symptoms.'),('Can I prevent an aneurysm from growing?','Controlling blood pressure, stopping smoking and following scan schedules help. Your doctor will advise for your case.')],
  rel=['vascular-emergencies','open-heart-surgery','varicose-veins-treatment']),
 dict(slug='vascular-emergencies', title='Vascular Emergencies', img='svc-vascular-emergency', cat='Vascular',
  short='Sudden problems of the blood vessels that need urgent medical attention.',
  meta='Vascular emergency guidance and consultation in Tirupati with Dr. Hemachandra Tokala. In an emergency call 108.',
  intro='Some blood-vessel problems start suddenly and can threaten life or a limb within hours. If you have symptoms like those below, do not wait for an appointment: call 108 or go to the nearest emergency department now. You may also phone the hospital to ask whether the surgeon can be reached.',
  cond=['Sudden blockage of an artery in the leg or arm (acute limb ischaemia)','Leaking or ruptured aneurysm','Aortic dissection (tear in the wall of the aorta)','Injury to a blood vessel with heavy bleeding','Sudden painful swelling of a leg'],
  signs=['Sudden cold, pale, painful or numb limb','Sudden, severe, tearing pain in the chest, back or abdomen','Bleeding that does not stop with pressure','Fainting with severe pain','Sudden severe swelling and pain in one leg'],
  appr=['Call 108 or reach the nearest emergency department first','Phone the hospital to ask whether urgent surgical review is possible','Urgent assessment, scans and treatment as the situation requires'],
  faq=[('Who should I call first in an emergency?','Call 108 or go to the nearest emergency department. Telephone numbers on this website are for the hospital; whether a surgeon can see you urgently must be confirmed by phone.'),('Can I book an emergency through the website form?','No. The appointment form is for non-urgent enquiries and is not monitored like an emergency line.')],
  rel=['aneurysm-repair','av-fistula-surgery','varicose-veins-treatment'], emergency=True),
]
SMAP = {s['slug']: s for s in SERVICES}

ARTICLES = [
 dict(slug='pvd-leg-pain-while-walking', title='Leg pain while walking: could it be PVD?', cat='Vascular', lang='Telugu + English', img='poster-pvd',
  alt='Telugu poster on peripheral vascular disease (PVD): symptoms and risk factors',
  meta='Telugu and English awareness on peripheral vascular disease (PVD): leg pain on walking, cold feet and slow-healing wounds, and who is at risk.',
  summary='Pain in the calves on walking, cold feet and slow-healing wounds can be signs of reduced blood flow in the leg arteries.'),
 dict(slug='weight-loss-injections-and-heart-health', title='Weight-loss injections (Ozempic) and heart health', cat='Heart', lang='Telugu + English', img='poster-weight-loss',
  alt='Telugu poster on weight-loss injections such as Ozempic and heart health',
  meta='Telugu awareness on weight-loss injections such as Ozempic and heart health: possible effects and why medical advice matters.',
  summary='Weight-loss injections can affect heart rate and cause dehydration in some people. They should be used only on a doctor\u2019s advice.'),
 dict(slug='heart-warning-signs', title='Heart warning signs: when to seek emergency care', cat='Heart', lang='Telugu + English', img=None, alt='',
  meta='Heart attack warning signs in Telugu and English: chest pain, breathlessness, cold sweat. Call 108 or go to the nearest emergency department.',
  summary='Chest pain, breathlessness, cold sweat or pain spreading to the arm or jaw may be signs of a serious heart problem.'),
]

# ---------- helpers ----------
def img(name, widths, sizes, alt, w, h, lazy=True, cls=''):
    ws = sorted(widths)
    ss = ', '.join(f'{{P}}assets/img/{name}-{x}.webp {x}w' for x in ws)
    return (f'<img src="{{P}}assets/img/{name}-{ws[-1]}.webp" srcset="{ss}" sizes="{sizes}" alt="{esc(alt)}" width="{w}" height="{h}"'
            f'{" loading=\"lazy\" decoding=\"async\"" if lazy else ""}{f" class=\"{cls}\"" if cls else ""}>')

def ld(obj): return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False) + '</script>'

PHYSICIAN = {"@type": "Physician", "name": DOC, "jobTitle": "Cardiothoracic and Vascular Surgeon", "medicalSpecialty": ["Cardiovascular", "Surgical"],
             "telephone": P1T, "email": EMAIL, "url": SITE + "/about.html", "image": SITE + "/assets/img/doctor-792.webp"}
BUSINESS = {"@context": "https://schema.org", "@type": "MedicalBusiness", "name": NAME, "url": SITE + "/", "image": SITE + "/assets/img/og-image.jpg",
            "telephone": [P1T, P2T], "email": EMAIL,
            "address": {"@type": "PostalAddress", "streetAddress": "5-5-345/A, Sarojini Devi Layout, Near Sneha Hospital, S.D. Road",
                        "addressLocality": "Tirupati", "addressRegion": "Andhra Pradesh", "addressCountry": "IN"},
            "medicalSpecialty": ["Cardiovascular", "Surgical"], "employee": PHYSICIAN}

def crumbs_ld(trail):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement":
            [{"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + '/' + u} for i, (n, u) in enumerate(trail)]}

NAVS = [('Home', 'index.html'), ('About', 'about.html'), ('Services', 'services/index.html'), ('Health awareness', 'awareness/index.html'), ('Contact', 'contact.html')]

def layout(path, title, desc, body, trail=None, extra_ld=None, section=None, og='assets/img/og-image.jpg'):
    depth = path.count('/'); P = '/' if path == '404.html' else '../' * depth
    cur = section or path
    nav = ''.join(f'<a href="{P}{u}"{" aria-current=\"page\"" if (u == cur or (u != "index.html" and u.rsplit("/", 1)[0] == cur.rsplit("/", 1)[0] and "/" in u and "/" in cur)) else ""}>{n}</a>' for n, u in NAVS)
    nav += f'<a class="emg" href="{P}contact.html#emergency">Emergency</a>'
    crumbs = ''
    if trail and len(trail) > 1:
        parts = []
        for i, (n, u) in enumerate(trail):
            parts.append(f'<span aria-current="page">{esc(n)}</span>' if i == len(trail) - 1 else f'<a href="{P}{u}">{esc(n)}</a>')
        crumbs = f'<nav class="crumbs wrap" aria-label="Breadcrumb">{" / ".join(parts)}</nav>'
    lds = ''.join(ld(x) for x in ([crumbs_ld(trail)] if trail and len(trail) > 1 else []) + (extra_ld or []))
    canon = SITE + '/' + ('' if path == 'index.html' else path)
    head = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{canon}">
<meta name="theme-color" content="#1a237e">
<meta property="og:type" content="website"><meta property="og:site_name" content="{esc(NAME)}">
<meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{canon}"><meta property="og:image" content="{SITE}/{og}"><meta property="og:locale" content="en_IN">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" sizes="32x32" href="{P}favicon-32.png"><link rel="apple-touch-icon" href="{P}apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Lora:wght@500;600;700&family=Noto+Sans+Telugu:wght@400;600&display=swap">
<link rel="stylesheet" href="{P}assets/css/style.css">
<!-- Google Search Console: add <meta name="google-site-verification" content="YOUR_CODE"> here after verifying the property. -->
<!-- Google Analytics: paste the GA4 snippet here only after the Privacy Policy is updated to mention it. No tracking ID is set. -->
{lds}
</head>
<body>
<a class="skip" href="#main">Skip to main content</a>
<header class="hdr"><div class="wrap">
<a class="brand" href="{P}index.html" aria-label="{esc(NAME)}, home">{img('logo', [96, 192], '46px', 'Liberty Heart and Vascular Surgery Hospital logo', 46, 46, lazy=False)}<span><b>Liberty &amp; <i>Heart &amp; Vascular</i> Surgery Hospital</b><small>Tirupati</small></span></a>
<button class="ham" id="ham" aria-label="Menu" aria-expanded="false" aria-controls="nav"><span></span><span></span><span></span></button>
<nav class="nav" id="nav" aria-label="Main">{nav}</nav>
</div></header>
{crumbs}
<main id="main">
{body}
</main>
<footer class="ftr"><div class="wrap">
<div class="grid">
<div><h3>{esc(NAME)}</h3><p>Cardiothoracic and vascular surgery consultations in Tirupati with {DOC}.</p><p>{esc(ADDR)}</p></div>
<div><h3>Contact</h3><ul><li><a href="tel:{P1T}">{P1}</a></li><li><a href="tel:{P2T}">{P2}</a></li><li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li><a href="{WA}" rel="noopener" target="_blank">WhatsApp</a></li></ul></div>
<div><h3>Services</h3><ul>{''.join(f'<li><a href="{P}services/{s["slug"]}.html">{esc(s["title"])}</a></li>' for s in SERVICES)}</ul></div>
<div><h3>Information</h3><ul><li><a href="{P}about.html">About</a></li><li><a href="{P}awareness/index.html">Health awareness</a></li><li><a href="{P}contact.html">Contact and appointments</a></li><li><a href="{P}privacy-policy.html">Privacy policy</a></li><li><a href="{P}medical-disclaimer.html">Medical disclaimer</a></li><li><a href="{P}terms-of-use.html">Terms of use</a></li></ul></div>
</div>
<div class="legal"><p>This website gives general information and does not replace a doctor\u2019s advice, diagnosis or treatment. In an emergency call 108 or go to the nearest emergency department.</p><p>&copy; 2026 {esc(NAME)}, Tirupati. All rights reserved.</p></div>
</div></footer>
<div class="sticky" role="navigation" aria-label="Quick actions"><a class="c" href="tel:{P1T}">Call</a><a class="w" href="{WA}" target="_blank" rel="noopener">WhatsApp</a><a class="b" href="{P}contact.html#appointment">Book</a></div>
<script src="{P}assets/js/config.js"></script>
<script src="{P}assets/js/main.js" defer></script>
</body>
</html>'''
    out = (head).replace('{P}', P)
    full = os.path.join(ROOT, path); os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, 'w', encoding='utf-8').write(out)
    pages.append(path)

def head_block(title, lead, tag=None):
    return f'<section class="pagehead"><div class="wrap">{f"<span class=tag>{esc(tag)}</span>" if tag else ""}<h1>{esc(title)}</h1><p>{lead}</p></div></section>'

def cta_box(msg='Book a consultation'):
    return f'<div class="card"><h3>{esc(msg)}</h3><p>Call, message on WhatsApp or send an appointment request. The hospital confirms the time with you.</p><div class="btns"><a class="btn green" href="tel:{P1T}">Call {P1}</a><a class="btn wa" href="{WA}" target="_blank" rel="noopener">WhatsApp</a><a class="btn red" href="{{P}}contact.html#appointment">Request appointment</a></div></div>'

EMG = f'<div class="alert" role="note"><h2>Emergency? Do not wait for an appointment.</h2><p>For severe chest pain, sudden breathlessness, fainting, or a sudden cold and painful limb, call <strong>108</strong> or go to the nearest emergency department. You may also phone the hospital on <a href="tel:{P1T}">{P1}</a> to ask whether the surgeon can see you urgently.</p></div>'

# ---------- home ----------
def home():
    svc = ''.join(f'<a class="card scard" href="{{P}}services/{s["slug"]}.html">{img(s["img"], [180, 360], "(max-width:560px) 45vw, 260px", s["title"] + " illustration", 360, 360)}<div><h3>{esc(s["title"])}</h3><p>{esc(s["short"])}</p></div></a>' for s in SERVICES)
    aw = ''.join(f'<a class="card" href="{{P}}awareness/{a["slug"]}.html"><span class="chip">{a["cat"]}</span><h3 style="margin-top:10px">{esc(a["title"])}</h3><p class="meta">{esc(a["summary"])}</p></a>' for a in ARTICLES)
    body = f'''<section class="hero"><div class="wrap">
<div><span class="tag">Cardiothoracic &amp; vascular surgery in Tirupati</span>
<h1>{esc(NAME)}</h1>
<p class="lead">Consultation and surgical care for heart, chest and blood-vessel conditions with <strong>{DOC}</strong>, M.Ch (CTS-NIMS). Your condition and options are explained clearly, and surgery is advised only when it is needed.</p>
<p class="te lead" lang="te">తిరుపతిలో గుండె, ఛాతీ మరియు రక్తనాళాల శస్త్రచికిత్స సేవలు.</p>
<div class="btns"><a class="btn red" href="contact.html#appointment">Request appointment</a><a class="btn green" href="tel:{P1T}">Call {P1}</a><a class="btn wa" href="{WA}" target="_blank" rel="noopener">WhatsApp</a></div></div>
<aside class="dcard" aria-label="Doctor">{img('doctor', [400, 792], '170px', 'Portrait of Dr. Hemachandra Tokala, cardiothoracic and vascular surgeon in Tirupati', 400, 390, lazy=False)}
<h2>{DOC}</h2><p class="role">Cardiothoracic &amp; Vascular Surgeon</p>
<div class="chips"><span class="chip r">M.Ch (CTS-NIMS)</span><span class="chip">M.B.B.S</span><span class="chip">D.N.B</span><span class="chip">FIAGES</span></div></aside>
</div></section>
<div class="strip"><div class="wrap">
<div><small>Phone</small><a href="tel:{P1T}">{P1}</a></div>
<div><small>OPD (please call to confirm)</small>Mon&ndash;Sat, 7:00 AM &ndash; 9:00 PM</div>
<div><small>Appointments</small><a href="{WA}" target="_blank" rel="noopener">WhatsApp or call</a></div>
<div><small>Location</small>S.D. Road, Tirupati</div></div></div>
<section class="sec"><div class="wrap"><div class="sechead"><h2>Heart, chest and vascular services</h2><p>Eight areas of care. Select one to see the conditions evaluated, warning signs and common questions.</p></div>
<div class="grid g4 svc">{svc}</div></div></section>
<section class="sec alt"><div class="wrap layout"><div class="prose"><h2>About the hospital and surgeon</h2>
<p>{NAME} is a heart and vascular surgery hospital on S.D. Road, Tirupati. {DOC} completed M.Ch in Cardiothoracic and Vascular Surgery at NIMS, Hyderabad, and holds M.B.B.S, D.N.B and FIAGES.</p>
<p>The approach is built on three values: <strong>Trust</strong>, <strong>Care</strong> and <strong>Precision</strong>.</p><div class="btns"><a class="btn" href="about.html">Read more about us</a></div></div>
<div>{img('signboard', [320, 535], '(max-width:900px) 90vw, 300px', 'Signboard of Liberty Heart and Vascular Surgery Hospital, S.D. Road, Tirupati', 535, 291)}<p class="meta" style="margin-top:8px">{esc(ADDR)}</p></div></div></section>
<section class="sec"><div class="wrap"><div class="sechead"><h2>Know the warning signs</h2></div>
<div class="layout"><div><ul class="ticks"><li>Chest pain, pressure or tightness, especially on effort</li><li>Breathlessness at rest or on light activity</li><li>Sudden cold sweat, dizziness or fainting</li><li>Pain spreading to the arm, jaw or back</li><li>Leg pain while walking, cold feet, or wounds that heal slowly</li></ul><p class="te" lang="te">ఛాతీలో నొప్పి, ఊపిరి ఆడకపోవడం, చల్లని చెమటలు వంటి లక్షణాలు ఉంటే వెంటనే అత్యవసర వైద్య సహాయం తీసుకోండి (108).</p></div>{EMG}</div></div></section>
<section class="sec alt"><div class="wrap"><div class="sechead"><h2>Health awareness</h2><p>Patient education in Telugu and English.</p></div><div class="grid g3">{aw}</div><div class="btns"><a class="btn" href="awareness/index.html">All articles</a></div></div></section>
<section class="sec"><div class="wrap">{cta_box('Need a consultation?')}</div></section>'''
    layout('index.html', 'Heart & Vascular Surgery Hospital in Tirupati | Dr. Hemachandra Tokala',
           'Liberty Heart & Vascular Surgery Hospital, Tirupati: cardiothoracic and vascular surgeon Dr. Hemachandra Tokala for heart, chest, varicose vein and AV fistula consultations.',
           body, extra_ld=[BUSINESS], section='index.html')

# ---------- about ----------
def about():
    body = head_block('About the hospital and surgeon', f'{NAME}, S.D. Road, Tirupati.') + f'''
<section class="sec"><div class="wrap layout"><div class="prose">
<h2>{DOC}</h2><p>Cardiothoracic and Vascular Surgeon</p>
<div class="chips" style="justify-content:flex-start;margin-bottom:16px"><span class="chip r">M.Ch (CTS-NIMS), NIMS Hyderabad</span><span class="chip">M.B.B.S</span><span class="chip">D.N.B</span><span class="chip">FIAGES</span></div>
<p>{DOC} is a cardiothoracic and vascular surgeon practising in Tirupati. He completed M.Ch in Cardiothoracic and Vascular Surgery at NIMS, Hyderabad. He is a former Assistant Professor at SIVMS and SVRRGGH.</p>
<h3>Areas of work</h3><ul class="ticks"><li>Heart surgery, including coronary bypass and valve conditions</li><li>Chest and lung surgery</li><li>Vascular surgery: varicose veins, AV fistula, aneurysm and vascular emergencies</li></ul>
<h3>Our approach</h3><p><strong>Trust:</strong> honest, plain explanation of your condition and options.<br><strong>Care:</strong> attention through consultation, tests, treatment and follow-up.<br><strong>Precision:</strong> careful attention to every detail of your treatment.</p>
<p>Not every patient needs surgery. Advice is given after examination and review of your reports.</p>
<h3>Find us</h3><p>{esc(ADDR)}<br>Phone: <a href="tel:{P1T}">{P1}</a>, <a href="tel:{P2T}">{P2}</a><br>Email: <a href="mailto:{EMAIL}">{EMAIL}</a></p>
<div class="btns"><a class="btn red" href="contact.html#appointment">Request appointment</a><a class="btn" href="contact.html">Directions and hours</a></div></div>
<aside class="aside"><div class="dcard">{img('doctor', [400, 792], '170px', 'Dr. Hemachandra Tokala', 400, 390)}<h2>{DOC}</h2><p class="role">Cardiothoracic &amp; Vascular Surgeon</p></div><div style="margin-top:16px">{img('signboard', [320, 535], '300px', 'Hospital signboard on S.D. Road, Tirupati', 535, 291)}</div></aside></div></section>'''
    layout('about.html', 'About Dr. Hemachandra Tokala and Liberty Hospital, Tirupati',
           'About Liberty Heart & Vascular Surgery Hospital and cardiothoracic and vascular surgeon Dr. Hemachandra Tokala, M.Ch (CTS-NIMS), in Tirupati.',
           body, trail=[('Home', 'index.html'), ('About', 'about.html')], extra_ld=[{"@context": "https://schema.org", **PHYSICIAN}], section='about.html')

# ---------- services ----------
def services():
    cards = ''.join(f'<a class="card scard" href="{s["slug"]}.html">{img(s["img"], [180, 360], "(max-width:560px) 90vw, 260px", s["title"] + " illustration", 360, 360)}<div><h2 style="font-size:1.1rem">{esc(s["title"])}</h2><p>{esc(s["short"])}</p></div></a>' for s in SERVICES)
    body = head_block('Heart, chest and vascular services', 'Eight areas of cardiothoracic and vascular care in Tirupati. Treatment is advised only after consultation.') + f'<section class="sec"><div class="wrap"><div class="grid g4 svc">{cards}</div><div style="margin-top:28px">{EMG}</div></div></section>'
    layout('services/index.html', 'Heart, Chest & Vascular Surgery Services in Tirupati', 'CABG, valve surgery, open heart surgery, varicose veins, AV fistula, aneurysm repair and vascular emergencies: services at Liberty Heart & Vascular Surgery Hospital, Tirupati.', body.replace('href="{P}', 'href="'), trail=[('Home', 'index.html'), ('Services', 'services/index.html')])
    for s in SERVICES:
        li = lambda xs: '<ul class="ticks">' + ''.join(f'<li>{esc(x)}</li>' for x in xs) + '</ul>'
        faqs = ''.join(f'<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in s['faq'])
        rel = ''.join(f'<li><a href="{r}.html">{esc(SMAP[r]["title"])}</a></li>' for r in s['rel'])
        top = EMG if s.get('emergency') else ''
        faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in s['faq']]}
        body = head_block(s['title'], esc(s['intro'].split('. ')[0] + '.')) + f'''
<section class="sec"><div class="wrap layout"><article class="prose">{top}
<h2>About this service</h2><p>{esc(s['intro'])}</p>
<h2>Conditions commonly evaluated</h2>{li(s['cond'])}
<h2>Symptoms and warning signs</h2>{li(s['signs'])}
<h2>Treatment approach</h2>{li(s['appr'])}
<h2>Consultation</h2><p>Bring previous reports, scans and your medicine list. After examination, the surgeon explains whether treatment is needed and what the options are. Outcomes differ for each patient and cannot be guaranteed.</p>
<h2>Frequently asked questions</h2>{faqs}
{f'<p class="note">{esc(REVIEW_NOTE)}</p>' if REVIEW_NOTE else ''}</article>
<aside class="aside">{cta_box().replace('{P}', '../')}<div class="card" style="margin-top:16px"><h3>Related services</h3><ul class="ticks">{rel}</ul></div></aside></div></section>'''
        layout(f'services/{s["slug"]}.html', f'{s["title"]} in Tirupati | Liberty Heart & Vascular Surgery Hospital', s['meta'], body,
               trail=[('Home', 'index.html'), ('Services', 'services/index.html'), (s['title'], f'services/{s["slug"]}.html')], extra_ld=[faq_ld], section='services/index.html')

# ---------- awareness ----------
TE_PVD = '''<div class="te" lang="te"><h3>నడిచేటప్పుడు కాళ్లలో నొప్పి వస్తుందా?</h3><p>ఇది కాళ్ల రక్తప్రసరణ తగ్గడానికి సంకేతం కావచ్చు. PVD (Peripheral Vascular Disease) అంటే కాళ్ల ధమనుల్లో రక్తప్రసరణ తగ్గడం.</p>
<h3>ముఖ్యమైన లక్షణాలు</h3><ul class="ticks"><li>నడిచేటప్పుడు పిక్కల్లో నొప్పి</li><li>పాదాలు చల్లగా ఉండటం</li><li>గాయాలు ఆలస్యంగా మానడం</li></ul>
<h3>ఎవరికి ప్రమాదం ఎక్కువ?</h3><ul class="ticks"><li>మధుమేహం (షుగర్)</li><li>పొగతాగే అలవాటు</li><li>అధిక రక్తపోటు (బీపీ)</li><li>అధిక కొలెస్ట్రాల్</li></ul>
<p><strong>లక్షణాలు ఉంటే వాస్కులర్ సర్జన్‌ను సంప్రదించండి.</strong></p></div>'''
EN_PVD = '''<h3>In English</h3><p>Peripheral vascular disease (PVD) means reduced blood flow to the leg arteries. Warning signs include pain in the calves while walking, cold feet and wounds that heal slowly. People with diabetes, smokers, and people with high blood pressure or high cholesterol are at higher risk. If you notice these signs, consult a vascular surgeon. A sudden cold, pale, painful leg is an emergency: call 108.</p>'''
TE_WL = '''<div class="te" lang="te"><h3>బరువు తగ్గించే ఇంజెక్షన్లతో గుండెకు ప్రమాదమా?</h3><p>త్వరగా బరువు తగ్గాలనే ఆలోచనతో ఇంజెక్షన్లు వాడుతున్నారా?</p>
<h3>గుండెపై ఎలాంటి ప్రభావాలు ఉండవచ్చు?</h3><ul class="ticks"><li>గుండె వేగంలో మార్పులు రావచ్చు.</li><li>హార్ట్ బీట్ కొద్దిగా పెరగవచ్చు.</li><li>వాంతులు, విరేచనాల వల్ల డీహైడ్రేషన్ కలగవచ్చు.</li><li>తీవ్రమైన డీహైడ్రేషన్ వల్ల గుండెపై ఒత్తిడి పెరగవచ్చు.</li></ul>
<p><strong>ముఖ్యమైన విషయం!</strong> Ozempic అందరికీ ప్రమాదకరం కాదు. కొంతమందిలో గుండె సంబంధిత ప్రయోజనాలు కూడా ఉండవచ్చు. కానీ వైద్యుల సలహా లేకుండా వాడటం ప్రమాదకరం.</p></div>'''
EN_WL = '''<h3>In English</h3><p>Weight-loss injections such as Ozempic can change heart rate in some people. Vomiting or diarrhoea can cause dehydration, and severe dehydration can put strain on the heart. These medicines are not dangerous for everyone, and in some people they may have heart-related benefits. They should be used only on a doctor\u2019s advice.</p>'''
TE_HW = '''<div class="te" lang="te"><h3>గుండె ప్రమాద సంకేతాలు</h3><ul class="ticks"><li>ఛాతీలో నొప్పి, ఒత్తిడి లేదా బిగుతు (ముఖ్యంగా శ్రమ చేసినప్పుడు)</li><li>విశ్రాంతిలో లేదా తేలికపాటి పనికే ఊపిరి ఆడకపోవడం</li><li>ఒక్కసారిగా చల్లని చెమటలు, తల తిరగడం లేదా స్పృహ తప్పడం</li><li>నొప్పి చేయి, దవడ లేదా వీపుకు వ్యాపించడం</li></ul><p>ఇవి తీవ్రమైన గుండె సమస్య లక్షణాలు కావచ్చు. వెంటనే అత్యవసర వైద్య సహాయం తీసుకోండి (108).</p></div>'''
EN_HW = '''<h3>In English</h3><ul class="ticks"><li>Chest pain, pressure or tightness, especially on effort</li><li>Breathlessness at rest or on light activity</li><li>Sudden cold sweat, dizziness or fainting</li><li>Pain spreading to the arm, jaw or back</li></ul><p>These can be signs of a serious heart problem. Seek emergency care immediately by calling 108.</p>'''
ABODY = {'pvd-leg-pain-while-walking': (TE_PVD, EN_PVD), 'weight-loss-injections-and-heart-health': (TE_WL, EN_WL), 'heart-warning-signs': (TE_HW, EN_HW)}

def awareness():
    cards = ''
    for a in ARTICLES:
        text = a['title'] + ' ' + a['summary'] + ' ' + a['cat'] + ' Telugu English'
        thumb = img(a['img'] + '', [480, 720], '(max-width:560px) 90vw, 340px', a['alt'], 480, 600) if a['img'] else ''
        cards += f'<a class="card" href="{a["slug"]}.html" data-article data-cat="{a["cat"]}" data-lang="{a["lang"]}" data-text="{esc(text)}">{thumb.replace("{P}", "../") if thumb else ""}<span class="chip" style="margin-top:12px;display:inline-block">{a["cat"]}</span><h2 style="font-size:1.15rem;margin-top:8px">{esc(a["title"])}</h2><p class="meta">{esc(a["summary"])}</p><p class="meta">{a["lang"]} &middot; {PUBLISHED}</p></a>'
    body = head_block('Health awareness centre', 'Patient education from the hospital in Telugu and English.') + f'''
<section class="sec"><div class="wrap">
<div class="filters" role="search"><label class="hp" for="aw-search">Search</label><input id="aw-search" type="search" placeholder="Search articles" aria-label="Search articles">
<select id="aw-cat" aria-label="Category"><option value="">All categories</option><option>Heart</option><option>Vascular</option></select>
<select id="aw-lang" aria-label="Language"><option value="">All languages</option><option>Telugu</option><option>English</option></select></div>
<div class="grid g3">{cards}</div><p id="aw-empty" class="empty" hidden>No articles match your search. Clear the search or change the filters.</p>
<p class="note" style="margin-top:28px">Awareness material is educational and does not replace a doctor\u2019s diagnosis or treatment.{(' ' + esc(REVIEW_NOTE)) if REVIEW_NOTE else ''}</p></div></section>'''
    layout('awareness/index.html', 'Health Awareness in Telugu & English | Liberty Heart Hospital, Tirupati', 'Heart and vascular health awareness articles in Telugu and English from Liberty Heart & Vascular Surgery Hospital, Tirupati.', body, trail=[('Home', 'index.html'), ('Health awareness', 'awareness/index.html')])
    for a in ARTICLES:
        te, en = ABODY[a['slug']]
        poster = ''
        if a['img']:
            poster = f'<button class="poster" data-full="../assets/img/{a["img"]}-720.webp" data-alt="{esc(a["alt"])}" aria-label="View poster full size">{img(a["img"], [480, 720], "(max-width:900px) 90vw, 300px", a["alt"], 480, 600, lazy=False).replace("{P}", "../")}</button>'
        art_ld = {"@context": "https://schema.org", "@type": "MedicalWebPage", "name": a['title'], "inLanguage": ["te", "en"], "author": {"@type": "Physician", "name": DOC}, "datePublished": "2026-12", "url": f"{SITE}/awareness/{a['slug']}.html"}
        body = head_block(a['title'], esc(a['summary'])) + f'''
<section class="sec"><div class="wrap layout"><article class="prose">
<p class="meta">Author: {DOC}, cardiothoracic and vascular surgeon &middot; Published: {PUBLISHED} &middot; Language: {a["lang"]}</p>
{f'<p class="note">{esc(REVIEW_NOTE)}</p>' if REVIEW_NOTE else ''}{te}{en}
{EMG}<p class="meta" style="margin-top:16px">This article is for general awareness and is not medical advice. See the <a href="../medical-disclaimer.html">medical disclaimer</a>.</p></article>
<aside class="aside">{poster}<div style="margin-top:16px">{cta_box().replace('{P}', '../')}</div></aside></div></section>
<div class="lb" id="lb" role="dialog" aria-modal="true" aria-label="Poster"><button aria-label="Close">&times;</button><img alt=""></div>'''
        layout(f'awareness/{a["slug"]}.html', f'{a["title"]} | Health Awareness', a['meta'], body, trail=[('Home', 'index.html'), ('Health awareness', 'awareness/index.html'), (a['title'], f'awareness/{a["slug"]}.html')], extra_ld=[art_ld], section='awareness/index.html')

# ---------- contact ----------
def contact():
    opts = ''.join(f'<option>{esc(s["title"])}</option>' for s in SERVICES)
    body = head_block('Contact and appointments', 'Call, message on WhatsApp or send an appointment request.') + f'''
<section class="sec"><div class="wrap layout"><div>
<h2 id="appointment">Request an appointment</h2>
<p class="meta">This sends an enquiry, not a confirmed booking. The hospital will contact you to confirm a time. Please do not enter medical records or detailed health information.</p>
<form id="appt" novalidate>
<div class="hp" aria-hidden="true"><label for="f-web">Leave empty</label><input id="f-web" name="website" tabindex="-1" autocomplete="off"></div>
<div class="row2"><div class="fg"><label for="f-name">Patient name *</label><input id="f-name" name="name" autocomplete="name" required><div class="err" id="f-name-err" role="alert"></div></div>
<div class="fg"><label for="f-phone">Mobile number *</label><input id="f-phone" name="phone" type="tel" inputmode="tel" autocomplete="tel" placeholder="10-digit number" required><div class="err" id="f-phone-err" role="alert"></div></div></div>
<div class="row2"><div class="fg"><label for="f-email">Email (optional)</label><input id="f-email" name="email" type="email" autocomplete="email"><div class="err" id="f-email-err" role="alert"></div></div>
<div class="fg"><label for="f-svc">Service required</label><select id="f-svc" name="service"><option value="">Not sure</option>{opts}</select></div></div>
<div class="row2"><div class="fg"><label for="f-date">Preferred date</label><input id="f-date" name="date" type="date"><div class="err" id="f-date-err" role="alert"></div></div>
<div class="fg"><label for="f-time">Preferred time</label><select id="f-time" name="time"><option value="">Any time</option><option>Morning</option><option>Afternoon</option><option>Evening</option></select></div></div>
<div class="fg"><label for="f-msg">Message</label><textarea id="f-msg" name="message" maxlength="500"></textarea></div>
<div class="fg"><label class="chk" for="f-consent"><input type="checkbox" id="f-consent" name="consent" required><span>I agree that the hospital may use these details to contact me about this enquiry, as described in the <a href="privacy-policy.html">privacy policy</a>. *</span></label><div class="err" id="f-consent-err" role="alert"></div></div>
<div id="appt-status" class="status" role="status" aria-live="polite"></div>
<button class="btn red" id="appt-send" type="submit">Send appointment request</button>
<noscript><p class="note">JavaScript is needed for this form. Please call <a href="tel:{P1T}">{P1}</a> or use <a href="{WA}">WhatsApp</a>.</p></noscript>
</form></div>
<aside><div class="card"><h2 style="font-size:1.2rem">Hospital details</h2>
<p><strong>Phone</strong><br><a href="tel:{P1T}">{P1}</a><br><a href="tel:{P2T}">{P2}</a></p>
<p><strong>WhatsApp</strong><br><a href="{WA}" target="_blank" rel="noopener">{P1}</a></p>
<p><strong>Email</strong><br><a href="mailto:{EMAIL}">{EMAIL}</a></p>
<p><strong>Address</strong><br>{esc(ADDR)}</p>
<table class="hours"><caption class="meta" style="text-align:left">OPD timings (please call to confirm)</caption><tr><td>Monday&ndash;Saturday</td><td>7:00 AM &ndash; 9:00 PM</td></tr><tr><td>Sunday</td><td>Emergency only</td></tr></table>
<div class="btns"><a class="btn" href="https://www.google.com/maps/search/?api=1&amp;query={MAPQ}" target="_blank" rel="noopener">Get directions</a></div></div></aside></div></section>
<section class="sec alt"><div class="wrap"><div id="emergency" style="scroll-margin-top:90px">{EMG}</div>
<h2 style="margin-top:32px">Map</h2><iframe class="map" title="Map showing Liberty Heart and Vascular Surgery Hospital, S.D. Road, Tirupati" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://maps.google.com/maps?q={MAPQ}&amp;z=16&amp;output=embed"></iframe></div></section>'''
    layout('contact.html', 'Contact & Book Appointment | Liberty Heart Hospital, Tirupati', 'Contact Liberty Heart & Vascular Surgery Hospital, Tirupati: phone numbers, address, directions, OPD timings, WhatsApp and appointment request form.', body, trail=[('Home', 'index.html'), ('Contact', 'contact.html')])

# ---------- legal ----------
def legal():
    L = lambda t: f'<p class="meta">Effective: {PUBLISHED}</p>' + t
    priv = L(f'''<h2>Who we are</h2><p>{NAME}, {esc(ADDR)}. Contact: <a href="mailto:{EMAIL}">{EMAIL}</a>, <a href="tel:{P1T}">{P1}</a>.</p>
<h2>What we collect</h2><p>When you send an appointment enquiry we collect: patient name, mobile number, optional email, service required, preferred date and time, and your message. Please do not include medical records or detailed health information in the form.</p>
<h2>Why we use it</h2><p>Only to respond to your enquiry and arrange an appointment. We do not sell your details or use them for advertising.</p>
<h2>How enquiries reach us</h2><p>The form opens WhatsApp with your details prefilled, or sends them to a form service chosen by the hospital. WhatsApp and any form service process the message under their own terms. Nothing is sent until you press send.</p>
<h2>Third-party content</h2><p>This website loads fonts from Google Fonts and a map from Google Maps, which means Google receives your IP address when those load. The site does not currently use advertising or analytics cookies. If analytics is added, this policy will be updated first.</p>
<h2>How long we keep it</h2><p>Enquiry details are kept only as long as needed to respond and for the hospital\u2019s record-keeping, and are then deleted.</p>
<h2>Your rights</h2><p>Under India\u2019s Digital Personal Data Protection Act, 2023, you may ask to access, correct or erase the personal data you gave us, and withdraw consent. Write to <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
<h2>Children</h2><p>Enquiries for a child should be sent by a parent or guardian.</p>''')
    disc = L('''<h2>General information only</h2><p>Content on this website is for general education. It does not replace consultation, diagnosis or treatment by a qualified doctor, and should not be used to decide about your own care.</p>
<h2>No guarantee of outcome</h2><p>Every patient is different. Nothing here guarantees a result, and not every patient with a heart, chest or vascular condition needs surgery.</p>
<h2>Emergencies</h2><p>For severe chest pain, sudden breathlessness, fainting, a sudden cold and painful limb or heavy bleeding, call 108 or go to the nearest emergency department. Do not use the website form in an emergency.</p>
<h2>Third-party links</h2><p>Links to WhatsApp, Google Maps and social platforms are provided for convenience. The hospital is not responsible for their content.</p>''')
    terms = L(f'''<h2>Using this website</h2><p>You may use this website for personal, lawful purposes. Content, images and the hospital name and logo belong to {NAME} or their owners and may not be copied for commercial use without permission.</p>
<h2>Appointment enquiries</h2><p>Submitting the form or a WhatsApp message is an enquiry only. An appointment exists only after the hospital confirms it to you.</p>
<h2>Accuracy</h2><p>We try to keep information accurate, but timings and services may change. Please call to confirm before visiting.</p>
<h2>Limitation</h2><p>To the extent the law allows, the hospital is not liable for loss arising from use of this website. Nothing here limits any right you have under law.</p>
<h2>Changes and law</h2><p>We may update these terms. They are governed by the laws of India. Questions: <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>''')
    for slug, t, d, b in [('privacy-policy', 'Privacy Policy', 'How Liberty Heart & Vascular Surgery Hospital, Tirupati handles appointment enquiry details.', priv), ('medical-disclaimer', 'Medical Disclaimer', 'Medical disclaimer for the Liberty Heart & Vascular Surgery Hospital website.', disc), ('terms-of-use', 'Terms of Use', 'Terms of use for the Liberty Heart & Vascular Surgery Hospital website.', terms)]:
        layout(f'{slug}.html', f'{t} | Liberty Heart & Vascular Surgery Hospital', d, head_block(t, '') .replace('<p></p>', '') + f'<section class="sec"><div class="wrap narrow prose">{b}</div></section>', trail=[('Home', 'index.html'), (t, f'{slug}.html')])

def notfound():
    layout('404.html', 'Page not found | Liberty Heart & Vascular Surgery Hospital', 'This page could not be found.', '<section class="sec"><div class="wrap narrow"><h1>Page not found</h1><p>The page you wanted does not exist or has moved. Try the <a href="/index.html">home page</a>, our <a href="/services/index.html">services</a> or <a href="/contact.html">contact page</a>.</p></div></section>')

home(); about(); services(); awareness(); contact(); legal(); notfound()
# fix: 404 uses root-absolute links; skip it in sitemap
sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for p in sorted(set(pages)):
    if p == '404.html': continue
    url = SITE + '/' + ('' if p == 'index.html' else p)
    sm.append(f'<url><loc>{url}</loc><lastmod>{TODAY}</lastmod></url>')
sm.append('</urlset>')
open(os.path.join(ROOT, 'sitemap.xml'), 'w').write('\n'.join(sm) + '\n')
open(os.path.join(ROOT, 'robots.txt'), 'w').write(f'User-agent: *\nAllow: /\nDisallow: /404.html\nSitemap: {SITE}/sitemap.xml\n')
print(len(pages), 'pages built')
