(function(){
'use strict';
var C=window.LIBERTY_CONFIG||{};
/* mobile menu */
var ham=document.getElementById('ham'),nav=document.getElementById('nav');
if(ham&&nav){
  ham.addEventListener('click',function(){var o=nav.classList.toggle('open');ham.setAttribute('aria-expanded',o)});
  document.addEventListener('keydown',function(e){if(e.key==='Escape'&&nav.classList.contains('open')){nav.classList.remove('open');ham.setAttribute('aria-expanded','false');ham.focus()}});
}
/* poster lightbox */
var lb=document.getElementById('lb');
if(lb){
  var lbi=lb.querySelector('img'),opener=null;
  document.querySelectorAll('[data-full]').forEach(function(b){b.addEventListener('click',function(){opener=b;lbi.src=b.dataset.full;lbi.alt=b.dataset.alt||'';lb.classList.add('open');lb.querySelector('button').focus()})});
  var close=function(){lb.classList.remove('open');lbi.removeAttribute('src');if(opener)opener.focus()};
  lb.addEventListener('click',function(e){if(e.target===lb||e.target.tagName==='BUTTON')close()});
  document.addEventListener('keydown',function(e){if(e.key==='Escape'&&lb.classList.contains('open'))close()});
}
/* awareness filters */
var fs=document.getElementById('aw-search');
if(fs){
  var items=[].slice.call(document.querySelectorAll('[data-article]')),cat=document.getElementById('aw-cat'),lang=document.getElementById('aw-lang'),empty=document.getElementById('aw-empty');
  var run=function(){
    var q=fs.value.trim().toLowerCase(),n=0;
    items.forEach(function(it){
      var ok=(!q||it.dataset.text.toLowerCase().indexOf(q)>-1)&&(!cat.value||it.dataset.cat===cat.value)&&(!lang.value||it.dataset.lang.indexOf(lang.value)>-1);
      it.hidden=!ok;if(ok)n++;
    });
    empty.hidden=n>0;
  };
  [fs,cat,lang].forEach(function(el){el.addEventListener('input',run)});
}
/* appointment form */
var f=document.getElementById('appt');
if(!f)return;
var st=document.getElementById('appt-status'),btn=document.getElementById('appt-send');
var d=document.getElementById('f-date');
if(d){
  var t=new Date(),pad=function(n){return (n<10?'0':'')+n},iso=function(x){return x.getFullYear()+'-'+pad(x.getMonth()+1)+'-'+pad(x.getDate())};
  d.min=iso(t);var m=new Date(t);m.setDate(m.getDate()+(C.maxDaysAhead||90));d.max=iso(m);
}
function setErr(id,msg){var el=document.getElementById(id),er=document.getElementById(id+'-err');if(el)el.setAttribute('aria-invalid',msg?'true':'false');if(er)er.textContent=msg||''}
function val(){
  var v={name:f.name.value.trim(),phone:f.phone.value.replace(/[\s\-()]/g,'').replace(/^(\+?91|0)/,''),email:f.email.value.trim(),service:f.service.value,date:f.date.value,time:f.time.value,message:f.message.value.trim()};
  var bad=null,fail=function(id,msg){setErr(id,msg);if(!bad)bad=id};
  ['f-name','f-phone','f-email','f-date','f-consent'].forEach(function(i){setErr(i,'')});
  if(v.name.length<2)fail('f-name','Enter the patient name.');
  if(!/^[6-9]\d{9}$/.test(v.phone))fail('f-phone','Enter a valid 10-digit Indian mobile number.');
  if(v.email&&!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v.email))fail('f-email','Enter a valid email address or leave it blank.');
  if(v.date){var today=new Date();today.setHours(0,0,0,0);var pd=new Date(v.date+'T00:00:00');if(isNaN(pd)||pd<today)fail('f-date','Choose today or a future date.');else if(d.max&&v.date>d.max)fail('f-date','Choose a date within the next '+(C.maxDaysAhead||90)+' days.')}
  if(!f.consent.checked)fail('f-consent','Please tick the consent box to continue.');
  if(bad){document.getElementById(bad).focus();return null}
  return v;
}
function show(cls,html){st.className='status '+cls;st.innerHTML=html;st.setAttribute('tabindex','-1');st.focus()}
function ref(){var a='ABCDEFGHJKLMNPQRSTUVWXYZ23456789',r='';for(var i=0;i<5;i++)r+=a[Math.floor(Math.random()*a.length)];return 'LHC-'+new Date().toISOString().slice(2,10).replace(/-/g,'')+'-'+r}
f.addEventListener('submit',function(e){
  e.preventDefault();
  if(f.website.value)return; /* honeypot */
  var v=val();if(!v)return;
  var key='lhc-last-'+v.phone+v.date+v.service,prev=sessionStorage.getItem(key);
  if(prev&&Date.now()-(+prev)<600000){show('bad','This request was already sent a few minutes ago. Please wait for the hospital to contact you, or call <a href="tel:+'+C.whatsapp+'">'+C.phoneDisplay+'</a>.');return}
  var r=ref();v.reference=r;
  var lines='Appointment enquiry ('+r+')\nName: '+v.name+'\nMobile: '+v.phone+(v.email?'\nEmail: '+v.email:'')+'\nService: '+(v.service||'Not sure')+(v.date?'\nPreferred date: '+v.date:'')+(v.time?'\nPreferred time: '+v.time:'')+(v.message?'\nMessage: '+v.message:'');
  if(C.formEndpoint){
    btn.disabled=true;btn.textContent='Sending…';
    fetch(C.formEndpoint,{method:'POST',headers:{'Content-Type':'application/json','Accept':'application/json'},body:JSON.stringify(v)})
      .then(function(x){if(!x.ok)throw new Error(x.status);sessionStorage.setItem(key,Date.now());f.reset();show('ok','<strong>Request sent. Reference: '+r+'.</strong> This is not a confirmed appointment. The hospital will call you on the number you gave to confirm a time.')})
      .catch(function(){show('bad','Your request could not be sent. Please try again, use WhatsApp, or call <a href="tel:+'+C.whatsapp+'">'+C.phoneDisplay+'</a>.')})
      .then(function(){btn.disabled=false;btn.textContent='Send appointment request'});
  }else{
    sessionStorage.setItem(key,Date.now());
    window.open('https://wa.me/'+C.whatsapp+'?text='+encodeURIComponent(lines),'_blank','noopener');
    show('ok','<strong>WhatsApp is opening with your details (reference '+r+').</strong> Press send there to complete your request. This is not a confirmed appointment until the hospital replies.');
  }
});
})();
