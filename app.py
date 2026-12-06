import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="İÜ Girişim Hub · Kampüs Venture Studio",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Streamlit'in kendi kaydırma çubuğunu kilitleyip kontrolü tamamen siteye veriyoruz
st.markdown("""
    <style>
        #MainMenu, header, footer {visibility: hidden;}
        .stApp {overflow: hidden;}
        .block-container {padding: 0 !important; max-width: 100% !important;}
        iframe {
            position: fixed;
            top: 0;
            left: 0;
            width: 100vw;
            height: 100vh;
            border: none;
        }
    </style>
""", unsafe_allow_html=True)

html_code = """
<!DOCTYPE html>
<html lang="tr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>İÜ Girişim Hub · Kampüs Venture Studio</title>
<meta name="description" content="Girişimcilik dünyasında sadece var olmayın, iz bırakın.">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=JetBrains+Mono:wght@400;500&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap">
<script src="https://cdn.tailwindcss.com/3.4.17"></script>
<style>
:root{--bg:#0C0507;--card:#1B0B10;--ink:#F7F3EE;--bord:#4A0E17;--crim:#6E1423;--gold:#E5C287;--cu:#C87D55;--line:rgba(247,243,238,.09);--mut:rgba(247,243,238,.66);color-scheme:dark;box-sizing:border-box;padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}
html{scroll-padding-top:calc(env(safe-area-inset-top,0px) + 7rem);scroll-behavior:smooth}
body{background:var(--bg);color:var(--ink);font:400 1rem/1.65 'Plus Jakarta Sans',system-ui,sans-serif;-webkit-font-smoothing:antialiased}
body::before{content:"";position:fixed;inset:0 0 auto;height:env(safe-area-inset-top,0px);background:rgba(12,5,7,.96);z-index:41}
#bg{position:fixed;inset:0;z-index:-1;pointer-events:none;background:radial-gradient(60% 50% at 90% 0,rgba(110,20,35,.5),transparent 70%),radial-gradient(45% 40% at 0 85%,rgba(200,125,85,.13),transparent 70%),linear-gradient(var(--line) 1px,transparent 1px) 0 0/100% 96px,linear-gradient(90deg,var(--line) 1px,transparent 1px) 0 0/96px 100%}
.wrap{width:min(1240px,calc(100% - 2.5rem));margin-inline:auto}.sec{padding-block:clamp(4rem,9vw,7.5rem)}
.mono{font-family:'JetBrains Mono',monospace}.ser{font-family:'Instrument Serif',serif;font-style:italic;font-weight:400}.gd{color:var(--gold)}
.h1,.h2,.h3,.t{font-weight:800;letter-spacing:-.045em;line-height:1.04}
.h1{font-size:clamp(2.5rem,6.2vw,5.4rem)}.h2{font-size:clamp(2rem,4.4vw,3.5rem)}.h3{font-size:1.8rem}.t{font-size:1.25rem;letter-spacing:-.03em}
.h1 .ser{color:var(--gold);font-size:1.12em}.h2 .ser{font-size:1.1em}
.lab{font:500 .72rem/1.4 'JetBrains Mono',monospace;letter-spacing:.14em;color:var(--gold)}
.cap{font:500 .72rem/1.4 'JetBrains Mono',monospace;color:var(--mut)}
.hd{position:sticky;top:env(safe-area-inset-top,0px);z-index:40;background:rgba(12,5,7,.96);border-bottom:1px solid var(--line)}
.nl{font-size:.85rem;font-weight:600;color:var(--mut);white-space:nowrap}.nl:hover{color:var(--gold)}
.btn{display:inline-flex;align-items:center;justify-content:center;border-radius:999px;padding:.85rem 1.5rem;font-weight:700;transition:.25s}
.sm{padding:.55rem 1rem;font-size:.85rem}.b1{background:var(--gold);color:#1a0a0e}.b1:hover{background:#f0d29e}
.b2{border:1px solid rgba(247,243,238,.3)}.b2:hover{border-color:var(--gold);color:var(--gold)}
:focus-visible{outline:2px solid var(--gold);outline-offset:3px}
.card{position:relative;overflow:hidden;background:var(--card);border:1px solid var(--line);border-radius:22px}
.sp::before{content:"";position:absolute;inset:0;border-radius:inherit;padding:1px;background:radial-gradient(260px circle at var(--mx,50%) var(--my,0),var(--sl,rgba(229,194,135,.9)),transparent 65%);-webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);mask-composite:exclude;opacity:0;transition:opacity .3s;pointer-events:none}
.sp::after{content:"";position:absolute;inset:0;background:radial-gradient(300px circle at var(--mx,50%) var(--my,0),rgba(229,194,135,.07),transparent 70%);opacity:0;transition:opacity .3s;pointer-events:none}
.sp:hover::before,.sp:hover::after{opacity:1}
@keyframes up{from{opacity:0;transform:translateY(22px)}}
.up{animation:up .9s cubic-bezier(.2,.7,.2,1) both;animation-delay:calc(var(--d,0)*90ms)}
.sr{position:absolute;opacity:0;pointer-events:none}.sg{display:flex;flex-wrap:wrap;gap:.4rem}.sg label{position:relative}
.seg{display:block;padding:.45rem .85rem;border:1px solid var(--line);border-radius:999px;font-size:.82rem;font-weight:600;color:var(--mut);cursor:pointer;transition:.2s}
.seg:hover{border-color:rgba(229,194,135,.5);color:var(--ink)}
input:checked+.seg{background:var(--gold);border-color:var(--gold);color:#1a0a0e}
input:focus-visible+.seg{outline:2px solid var(--gold);outline-offset:3px}
.rm{margin-top:1.1rem;padding:1rem 1.1rem;border:1px solid var(--line);border-radius:14px;background:rgba(229,194,135,.05)}
.lt{background:var(--ink);color:var(--bord);border-color:transparent;--sl:rgba(110,20,35,.6)}
.n{color:var(--gold);font-size:.8rem}.lt .n{color:var(--crim)}
.q{font-family:'Instrument Serif',serif;font-style:italic;font-size:1.5rem;line-height:1.25;margin:.8rem 0}.lt .q{font-size:clamp(1.8rem,3.2vw,2.8rem)}
.d{color:var(--mut);font-size:.92rem}.lt .d{color:rgba(74,14,23,.8)}
.bs{position:absolute;right:-1.5rem;bottom:-1.5rem;width:12rem;fill:var(--bord);opacity:.12}
.tk{overflow:hidden;border-block:1px solid var(--line);padding:1rem 0;color:var(--mut);font-size:.8rem}
.tr{display:inline-block;white-space:nowrap;animation:tk 70s linear infinite}@keyframes tk{to{transform:translateX(-50%)}}
.ah{display:flex;width:100%;justify-content:space-between;align-items:center;gap:1rem;text-align:left;padding:1.3rem 0;border-top:1px solid var(--line)}
.ah b{display:block;font-size:1.15rem;letter-spacing:-.02em}.ah .mono{color:var(--gold);font-size:.72rem}.ah svg{flex:none;transition:.3s}.o .ah svg{transform:rotate(45deg)}
.ap{display:grid;grid-template-rows:0fr;transition:grid-template-rows .35s}.o .ap{grid-template-rows:1fr}.ap>div{overflow:hidden}
.ap p{color:var(--mut);padding:0 2rem 1.4rem 0;max-width:60ch}
.pc{display:flex;flex-direction:column;align-items:flex-start;gap:.7rem;padding:1.5rem;text-align:left;transition:border-color .3s}.pc:hover{border-color:rgba(229,194,135,.35)}
.pi{width:2.6rem;color:var(--gold)}.pn{font-weight:800;font-size:1.3rem;letter-spacing:-.03em}.pk{font-size:.75rem;color:var(--mut)}
.pd{color:var(--mut);font-size:.9rem;display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden}
.bd{display:inline-flex;align-items:center;gap:.45rem;font:500 .7rem/1 'JetBrains Mono',monospace;padding:.4rem .65rem;border-radius:999px;border:1px solid currentColor}
.bd::before{content:"";width:.45rem;height:.45rem;border-radius:50%;background:currentColor}
.g{color:var(--gold)}.c{color:var(--cu)}.r{color:#d98a96}
.rs{font-weight:600;margin:.2rem 0 1rem}
.ov{position:fixed;inset:0;z-index:60;background:rgba(6,2,3,.84);display:flex;align-items:center;justify-content:center;padding:calc(1rem + env(safe-area-inset-top,0px)) 1rem calc(1rem + env(safe-area-inset-bottom,0px))}.ov[hidden]{display:none}
.md{position:relative;background:var(--ink);color:var(--bord);border-radius:24px;width:min(640px,100%);max-height:100%;overflow:auto;padding:1.7rem}
.md :focus-visible{outline-color:var(--crim)}.md .seg{color:var(--bord);border-color:rgba(74,14,23,.25)}.md .seg:hover{border-color:var(--bord)}
.md input:checked+.seg{background:var(--bord);border-color:var(--bord);color:var(--ink)}
.md .g{color:#7a5a1c}.md .c{color:#8a4a24}.md .r{color:var(--crim)}
.x{position:absolute;top:1rem;right:1rem;width:2.5rem;height:2.5rem;border-radius:50%;display:grid;place-items:center;border:1px solid rgba(74,14,23,.25)}
.tabs{display:flex;gap:.4rem;margin:1.2rem 0;padding:.3rem;background:rgba(74,14,23,.08);border-radius:18px}
.tabs button{flex:1;padding:.6rem .8rem;border-radius:14px;font-weight:700;font-size:.85rem}.tabs [aria-selected=true]{background:var(--bord);color:var(--ink)}
.fm{display:grid;gap:.9rem}.fl label,.fl legend{display:block;font-weight:700;font-size:.85rem;margin-bottom:.3rem}
.in{width:100%;background:#fff;border:1px solid rgba(74,14,23,.28);border-radius:12px;padding:.65rem .8rem;color:var(--bord)}.in[aria-invalid=true]{border-color:#b3261e}
.er{display:block;color:#b3261e;font-size:.78rem;min-height:1em}
.bk{background:var(--bord);color:var(--ink)}.bk:hover{background:var(--crim)}
.dl dt{font:500 .72rem 'JetBrains Mono',monospace;color:var(--crim);margin-top:1rem}.dl dd{margin:.2rem 0 0;font-weight:500}
.chip{border:1px solid rgba(74,14,23,.3);border-radius:8px;padding:.2rem .55rem;font-size:.85rem}
@media(prefers-reduced-motion:reduce){*,::before,::after{animation:none!important;transition:none!important;scroll-behavior:auto!important}}
</style>
</head>
<body>
<div id="bg"></div>
<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>
<symbol id="star" viewBox="0 0 32 32"><path d="M16 2l3.4 10.6L30 16l-10.6 3.4L16 30l-3.4-10.6L2 16l10.6-3.4z"/></symbol>
<symbol id="lg" viewBox="0 0 110 52">
  <defs>
    <clipPath id="pill-clip">
      <rect x="0" y="0" width="110" height="52" rx="26"/>
    </clipPath>
  </defs>
  <g clip-path="url(#pill-clip)">
    <rect x="0" y="0" width="110" height="52" rx="26" fill="#4B0E11"/>
    <path d="M 16.5 2 Q 20.5 21 34 21 L 87 0 L 89 0 L 34.5 22.5 Q 24 26 29.5 50 L 28 50 Q 22 30 0 35 L 0 33.5 Q 17.5 27.5 15.5 2 Z" fill="#FAF5F5"/>
  </g>
</symbol>
</defs></svg>

<header class="hd"><div class="wrap flex flex-wrap items-center justify-between gap-x-6 py-3">
 <a href="#top" class="flex items-center gap-2.5" aria-label="İÜ Girişim Hub">
  <img id="logo-top" alt="İÜ Girişim Hub" class="h-8 w-auto rounded-full object-contain">
  <span class="font-extrabold tracking-tight">Girişim Hub</span>
</a>
 <nav aria-label="Bölümler" class="order-3 flex w-full gap-5 overflow-x-auto pt-2 md:order-none md:w-auto md:pt-0"><a class="nl" href="#vizyon">Vizyon</a><a class="nl" href="#formatlar">Formatlar</a><a class="nl" href="#studio">Studio</a><a class="nl" href="#kurucu">Kurucu eşleştirme</a></nav>
 <button class="btn b1 sm" data-o="0">Ekosisteme Katıl</button>
</div></header>

<main id="top">
<section class="sec pt-10 lg:pt-16"><div class="wrap grid items-start gap-12 ">
 <div class="lg:pt-6">
  <p class="lab up">İSTANBUL ÜNİVERSİTESİ · VENTURE STUDIO &amp; EKOSİSTEM</p>
  <h1 class="h1 up mt-6" style="--d:1">Fikirler sadece konuşulmaz; <span class="ser">geliştirilir</span> ve hayata geçirilir.</h1>
  <p class="up mt-7 max-w-xl text-lg" style="--d:2;color:var(--mut)">Yılın 365 günü açık: üretim, prototipleme ve girişim geliştirme tek çatıda. Fikrini getir; prototipe, doğrulanmış iş modeline ve ekibe dönüştürelim.</p>
  <div class="up mt-9 flex flex-wrap gap-3" style="--d:3"><button class="btn b2" data-o="0">Ekosisteme Katıl</button></div>
 </div>
 </div></section>

<div class="tk" aria-hidden="true"><div class="tr mono" id="tkr"></div></div>

<section id="vizyon" class="sec"><div class="wrap">
 <p class="lab">RESMÎ VİZYON İLKELERİ</p>
 <h2 class="h2 mt-4 max-w-4xl">Girişimcilik dünyasında sadece var olmayın, <span class="ser gd">iz bırakın.</span></h2>
 <div id="bn" class="mt-12 grid gap-4 md:grid-cols-2 lg:grid-cols-6"></div>
</div></section>

<section id="formatlar" class="sec"><div class="wrap grid gap-10 lg:grid-cols-5">
 <div class="lg:col-span-2"><p class="lab">KALICI ÜRETİM FORMATLARI</p><h2 class="h2 mt-4">Etkinlik broşürü değil, müfredat.</h2><p class="mt-5 max-w-md" style="color:var(--mut)">Her dönem yeniden açılan beş format. Takvime değil ihtiyaca bağlı: hazır olduğunda katılırsın.</p></div>
 <div id="ac" class="lg:col-span-3" style="border-bottom:1px solid var(--line)"></div>
</div></section>

<section id="studio" class="sec"><div class="wrap">
 <p class="lab">VENTURE STUDIO VİTRİNİ</p><h2 class="h2 mt-4">Hub’da inşa edilen projeler.</h2>
 <p class="mt-5 max-w-xl" style="color:var(--mut)">Bir karta tıkla: problemi, hedef pazarı, gelir modelini ve teknik mimariyi incele.</p>
 <div id="pj" class="mt-10 grid gap-4 sm:grid-cols-2 lg:grid-cols-4"></div>
</div></section>

<section id="kurucu" class="sec"><div class="wrap">
 <p class="lab">KURUCU EŞLEŞTİRME &amp; EKİP MİMARI</p><h2 class="h2 mt-4">Eksik halkayı bul.</h2>
 <p class="mt-5 max-w-xl" style="color:var(--mut)">Elindeki yetkinlikleri işaretle; ideal kurucu ortağını ve kulüp içi eşleşmeni anında çıkaralım.</p>
 <div class="mt-10 grid gap-4 lg:grid-cols-2">
  <div class="card p-7"><fieldset id="mc"><legend class="cap">Yetkinliklerini seç</legend><div class="sg mt-4"></div></fieldset></div>
  <div class="card p-7" id="mr" aria-live="polite"></div>
 </div>
</div></section>
</main>

<footer style="border-top:1px solid var(--line)"><div class="wrap flex flex-wrap items-center justify-between gap-6 py-12">
 <div><img id="logo-bot" alt="İÜ Girişim Hub" class="h-10 w-auto rounded-full object-contain">Fikrin varsa masan hazır.</p><p class="cap mt-2">@iugirisimhub · © İstanbul Üniversitesi Girişim Hub</p></div>
 <div class="flex flex-wrap gap-3"><button class="btn b1" data-o="0">Ekosisteme Üye Ol</button><button class="btn b2" data-o="1">Projeni Değerlendirmeye Sun</button></div>
</div></footer>

<div class="ov" id="apply" hidden role="dialog" aria-modal="true" aria-labelledby="at"><div class="md">
 <button class="x" data-c aria-label="Kapat"></button>
 <h2 id="at" class="h3">Hub’a başvur</h2>
 <div class="tabs" role="tablist"><button role="tab" id="t0" aria-controls="f0" aria-selected="true">Ekosisteme Üye Ol</button><button role="tab" id="t1" aria-controls="f1" aria-selected="false" tabindex="-1">Projeni / MVP’ni Ön Değerlendirmeye Sun</button></div>
 <form id="f0" class="fm" role="tabpanel" aria-labelledby="t0" novalidate></form>
 <form id="f1" class="fm" role="tabpanel" aria-labelledby="t1" novalidate hidden></form>
</div></div>
<div class="ov" id="proj" hidden role="dialog" aria-modal="true" aria-labelledby="pt"><div class="md" id="pb"></div></div>

<script>
const LOGO_DATA = "data:image/jpeg;base64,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";
document.getElementById('logo-top').src = LOGO_DATA;
document.getElementById('logo-bot').src = LOGO_DATA;
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const XI='<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg>';
$$('.x').forEach(b=>b.innerHTML=XI);

/* ---- Modal altyapısı ---- */
let cur,last;
const op=el=>{last=document.activeElement;cur=el;el.hidden=false;document.body.style.overflow='hidden';($('[role=tab][aria-selected=true]',el)||$('.x',el)).focus()};
const cl=()=>{if(!cur)return;cur.hidden=true;cur=null;document.body.style.overflow='';if(last)last.focus()};
document.addEventListener('keydown',e=>{if(!cur)return;
 if(e.key=='Escape'){cl();return}
 if(e.key=='Tab'){const f=$$('button,input,select,textarea',cur).filter(x=>x.offsetParent&&x.tabIndex>=0);if(!f.length)return;const a=f[0],z=f[f.length-1];
  if(e.shiftKey&&document.activeElement==a){e.preventDefault();z.focus()}else if(!e.shiftKey&&document.activeElement==z){e.preventDefault();a.focus()}}});
document.addEventListener('click',e=>{if(e.target.closest('[data-c]')||e.target.classList.contains('ov'))cl()});
document.addEventListener('pointermove',e=>{const c=e.target.closest&&e.target.closest('.sp');if(c){const r=c.getBoundingClientRect();c.style.setProperty('--mx',e.clientX-r.left+'px');c.style.setProperty('--my',e.clientY-r.top+'px')}});
const tab=i=>{$$('[role=tab]').forEach((b,j)=>{b.setAttribute('aria-selected',j==i);b.tabIndex=j==i?0:-1});$('#f0').hidden=i!=0;$('#f1').hidden=i!=1};
$$('[role=tab]').forEach((b,i)=>b.onclick=()=>tab(i));
$('.tabs').onkeydown=e=>{if(e.key=='ArrowRight'||e.key=='ArrowLeft'){const i=e.key=='ArrowRight'?1:0;tab(i);$('#t'+i).focus()}};
$$('[data-o]').forEach(b=>b.onclick=()=>{tab(+b.dataset.o);op($('#apply'))});

/* ---- 2 · Vizyon ilkeleri: bento ---- */
const V=[
['Konuşmaktan İnşaya','Bizim için fikirler sadece konuşulmaz; geliştirilir ve hayata geçirilir.','Ham düşüncelerin çalışan prototiplere (MVP) ve doğrulanmış iş modellerine dönüştüğü mühendislik ve tasarım süreci.'],
['Güvenli ve Cesur Alan','Her öğrencinin kendini geliştirebileceği, güvenli ama aynı zamanda cesur bir alan yaratmayı amaçlarız.','Hata yapmaktan korkulmayan, yargısız deneme ve disiplinlerarası üretim kültürü.'],
['Sürdürülebilir Etki','Vizyonumuz; yaratıcılığı, iş birliğini ve sürdürülebilir etkiyi merkeze alır.','Şirketleşme öncesi birim ekonomisi, nakit akışı disiplini ve toplumsal/ekonomik kalıcı değer üretimi.'],
['Ekosisteme Yön Veren Gençlik',"Türkiye'de ve dünyada gençlerin girişimcilik ekosistemine yön verebildiği güçlü bir topluluk olmayı hedefleriz.",'Kampüs sınırlarını aşan ulusal ve küresel vizyon.'],
['Birlikte Büyüme Kültürü','Çünkü biz, geleceğin girişimcilerinin bugün birlikte büyüdüğüne inanıyoruz.','Kolektif zekâ ve akran öğrenmesi ağı.']];
const BC=['md:col-span-2 lg:col-span-3 lg:row-span-2 lt','lg:col-span-3','lg:col-span-3','lg:col-span-4','lg:col-span-2'];
$('#bn').innerHTML=V.map((v,i)=>`<article class="card sp p-7 ${BC[i]}"><span class="mono n">0${i+1}</span><h3 class="t mt-3">${v[0]}</h3><p class="q">“${v[1]}”</p><p class="d">${v[2]}</p>${i?'':'<svg class="bs" viewBox="0 0 32 32" aria-hidden="true"><use href="#star"/></svg>'}</article>`).join('');
const tk=V.map(v=>v[0]).join('  ✦  ')+'  ✦  ';$('#tkr').textContent=tk.repeat(3)+tk.repeat(3);

/* ---- 3 · Kalıcı formatlar: akordeon ---- */
const FM=[
['48 Saatlik MVP Sprint','Ideathon maratonu','Problem keşfinden ekip kurulumuna, 48 saatte çalışan prototip ve yatırımcı jürisi sunumuna uzanan yoğun üretim kampı.'],
['Zero-to-One Ürün & Teknoloji Bootcamp','Atölye serisi','Yapay zekâ entegrasyonu, modern web/SaaS mimarisi, veri analitiği ve hızlı prototipleme atölyeleri.'],
['Finansman & Birim Ekonomisi Serisi','Eğitim serisi','Şirketleşme öncesi nakit akışı refleksi, CAC/LTV dengesi, değerleme, teşvikler (TÜBİTAK BİGG / Teknopark) ve term sheet okuryazarlığı.'],
['Açık Girişim Laboratuvarı (Open Venture Lab)','Sürekli atölye','Haftalık açık çalışma oturumları; fikir sahiplerinin yazılımcı, tasarımcı ve stratejistlerle aynı masada ürün inşa ettiği sürekli atölye.'],
['Demo Day & Kuluçka Köprüsü','Final sahnesi','Olgunlaşan öğrenci projelerinin teknopark kuluçka merkezleri, melek yatırımcılar ve girişim sermayesi analistleriyle buluşturulduğu final sahnesi.']];
$('#ac').innerHTML=FM.map((f,i)=>`<div class="ac${i?'':' o'}"><h3><button class="ah" aria-expanded="${!i}" aria-controls="ap${i}"><span><b>${f[0]}</b><span class="mono">${f[1]}</span></span><svg width="20" height="20" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"><path d="M10 3v14M3 10h14"/></svg></button></h3><div class="ap" id="ap${i}"${i?' inert':''}><div><p>${f[2]}</p></div></div></div>`).join('');
$('#ac').onclick=e=>{const b=e.target.closest('.ah');if(!b)return;const a=b.closest('.ac'),open=!a.classList.contains('o');
 $$('.ac').forEach(x=>{x.classList.remove('o');$('.ah',x).setAttribute('aria-expanded',false);$('.ap',x).inert=true});
 if(open){a.classList.add('o');b.setAttribute('aria-expanded',true);$('.ap',a).inert=false}};

/* ---- 4A · Proje vitrini (ÖRNEK İÇERİK: gerçek projelerle değiştir) ---- */
const IC={s:'<path d="M24 7l16 9-16 9L8 16zM8 24l16 9 16-9M8 32l16 9 16-9"/>',e:'<path d="M9 38C9 20 21 9 40 8c0 19-10 30-26 30M9 38l17-16"/>',f:'<path d="M7 40h34M13 40V27M22 40V17M31 40V23M40 40V9"/>',a:'<circle cx="11" cy="14" r="4"/><circle cx="11" cy="34" r="4"/><circle cx="36" cy="24" r="6"/><path d="M15 15l16 7M15 33l16-7"/>'};
const BG={g:'MVP Yayında',c:'Kuluçka Hazırlık',r:'Ar-Ge Aşaması'};
const PJ=[
{n:'TedarikPilot',k:'s',c:'B2B SaaS',b:'g',p:'KOBİ’lerin sipariş ve tedarik takibi e-tablolarda dağılıyor; gecikmeler görünmez kalıyor.',m:'10–200 çalışanlı üretici ve toptancı KOBİ’ler.',r:'Aylık abonelik; kullanıcı sayısına göre katmanlı paketler.',a:'Web arayüz→REST API→PostgreSQL→Bildirim servisi'},
{n:'Karbon Kâhyası',k:'e',c:'Sürdürülebilirlik',b:'r',p:'Kurumların enerji ve atık verisi dağınık; azaltım hedefleri ölçülemiyor.',m:'Üniversiteler, yurtlar ve ofis binaları.',r:'Yıllık lisans ve ölçüm danışmanlığı.',a:'Sayaç verisi→Veri hattı→Analitik panel→Rapor çıktısı'},
{n:'TahsilatPilot',k:'f',c:'Fintech',b:'c',p:'Serbest çalışanlar ve mikro işletmeler vadesi geçen alacaklarını takip edemiyor.',m:'Serbest meslek sahipleri ve mikro işletmeler.',r:'Tahsil edilen tutardan komisyon ve premium abonelik.',a:'Mobil istemci→Ödeme sağlayıcı entegrasyonu→Kural motoru'},
{n:'Notlar Atlası',k:'a',c:'Yapay Zekâ',b:'c',p:'Öğrenciler ders notlarında aradığını bulamıyor; bilgi dağınık dosyalarda kayboluyor.',m:'Üniversite öğrencileri ve eğitim kurumları.',r:'Freemium bireysel plan ve kurumsal lisans.',a:'Doküman işleme→Vektör arama→LLM katmanı→Web arayüz'}];
$('#pj').innerHTML=PJ.map((p,i)=>`<button class="card sp pc" data-p="${i}"><svg viewBox="0 0 48 48" class="pi" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${IC[p.k]}</svg><span class="bd ${p.b}">${BG[p.b]}</span><span class="pn">${p.n}</span><span class="mono pk">${p.c}</span><span class="pd">${p.p}</span></button>`).join('');
$('#pj').onclick=e=>{const b=e.target.closest('[data-p]');if(!b)return;const p=PJ[b.dataset.p];
 $('#pb').innerHTML=`<button class="x" data-c aria-label="Kapat">${XI}</button><span class="bd ${p.b}">${BG[p.b]}</span><h2 id="pt" class="h3 mt-4">${p.n}</h2><p class="mono" style="font-size:.78rem">${p.c}</p><dl class="dl">${[['Çözülen problem',p.p],['Hedef pazar',p.m],['Gelir modeli',p.r]].map(x=>`<dt>${x[0]}</dt><dd>${x[1]}</dd>`).join('')}<dt>Teknik mimari</dt><dd class="flex flex-wrap items-center gap-2">${p.a.split('→').map(x=>`<span class="chip">${x}</span>`).join('<span aria-hidden="true">›</span>')}</dd></dl>`;
 op($('#proj'))};

/* ---- 4B · Kurucu eşleştirme ---- */
const M=[ // [anahtar, etiket, ideal ortak, kritik açık, departman, öncelik ağırlığı]
['ai','Yazılım / AI','Yazılım ve yapay zekâ ortağı','Ürünü kimin inşa edeceği belirsiz: prototip hızı ve teknik bağımsızlık risk altında.','Ürün & Teknoloji',5],
['bd','İş Geliştirme / Satış','İş geliştirme ve satış ortağı','İlk müşteriye kimin ulaşacağı belirsiz: ürün pazara çıkmadan eskiyebilir.','İş Geliştirme',5],
['fin','Finans / Operasyon','Finans ve operasyon ortağı','Birim ekonomisini ve nakit akışını kimin yöneteceği belirsiz.','Finans & Operasyon',3],
['ux','UI/UX Tasarım','Ürün tasarımcısı','Kullanıcı deneyimini kimin şekillendireceği belirsiz: benimsenme ve dönüşüm düşer.','Ürün & Teknoloji',2],
['dom','Sektör Uzmanlığı','Sektör uzmanı','Sektör bilgisi eksik: problemi yanlış çerçeveleme ve yanlış müşteri riski var.','Topluluk & Eşleştirme',2]];
$('#mc .sg').innerHTML=M.map(m=>`<label><input type="checkbox" class="sr" value="${m[0]}"><span class="seg">${m[1]}</span></label>`).join('');
function match(){
 const sel=$$('#mc input:checked').map(x=>x.value),has=k=>sel.includes(k);
 const g=M.filter(m=>!has(m[0])).map(m=>[m,m[5]+((m[0]=='ai'&&has('bd'))||(m[0]=='bd'&&has('ai'))?3:0)]).sort((a,b)=>b[1]-a[1]).map(x=>x[0]);
 $('#mr').innerHTML=!sel.length?'<p class="cap">Sonuç</p><p class="rs">Yetkinliklerini işaretle; ideal kurucu ortağını ve eksik halkayı burada göreceksin.</p>'
 :!g.length?'<p class="cap">Ekip dengesi</p><p class="rs mono">5/5 yetkinlik</p><p class="rs">Dengeli ekip: kritik açık yok. Sıradaki adım Demo Day &amp; Kuluçka Köprüsü’ne hazırlanmak.</p>'
 :`<p class="cap">Ekip dengesi</p><p class="rs mono">${sel.length}/5 yetkinlik</p><p class="cap">İdeal kurucu ortağı</p><p class="rs">${g[0][2]}${g[1]?` — ikinci öncelik: ${g[1][2].toLocaleLowerCase('tr')}`:''}.</p><p class="cap" style="color:var(--cu)">Kritik yetkinlik açığı</p><p class="rs">${g[0][3]}</p><p class="cap">Kulüp içi eşleşme</p><p class="rs">${g[0][4]} departmanı ve Açık Girişim Laboratuvarı’nın haftalık oturumları.</p>`;
}
$('#mc').onchange=match;match();

/* ---- Başvuru formları ---- */
const FD={f0:[['name','Ad-Soyad','t'],['dept','İÜ Fakülte / Bölüm','t'],['yr','Sınıf','s',['Hazırlık','1. sınıf','2. sınıf','3. sınıf','4. sınıf','Lisansüstü']],['sk','Yetkinlik etiketleri','c',['Yazılım & AI','Ürün & Tasarım','İş Geliştirme','Finans & Analiz','Pazarlama & Büyüme','Sürdürülebilirlik']],['why','Kısa motivasyon','a']],
f1:[['pn','Proje adı','t'],['cat','Sektör kategorisi','s',['B2B SaaS','Sürdürülebilirlik','Fintech','Yapay Zekâ','Eğitim Teknolojileri','Diğer']],['prob','Çözülen temel problem','a'],['cu','Hedef müşteri','s',['B2B','B2C']],['stg','Mevcut aşama','s',['Ham fikir','Prototip / MVP','İlk gelir']],['need','Ekip ihtiyacı','a']]};
const fld=(f,k)=>{const [n,l,t,o]=f,id=k+n;
 if(t=='c')return `<fieldset class="fl"><legend>${l}</legend><div class="sg">${o.map(x=>`<label><input type="checkbox" class="sr" name="${n}" value="${x}"><span class="seg">${x}</span></label>`).join('')}</div><small class="er" id="${id}e"></small></fieldset>`;
 const c=t=='t'?`<input id="${id}" name="${n}" class="in" autocomplete="off">`:t=='a'?`<textarea id="${id}" name="${n}" rows="3" class="in"></textarea>`:`<select id="${id}" name="${n}" class="in"><option value="">Seçiniz</option>${o.map(x=>`<option>${x}</option>`).join('')}</select>`;
 return `<div class="fl"><label for="${id}">${l}</label>${c}<small class="er" id="${id}e"></small></div>`};
Object.entries(FD).forEach(([k,fs])=>{
 const f=$('#'+k);
 f.innerHTML=fs.map(x=>fld(x,k)).join('')+`<button class="btn bk" type="submit">${k=='f0'?'Başvuruyu gönder':'Projeyi değerlendirmeye sun'}</button>`;
 const chk=()=>{let bad;fs.forEach(x=>{const n=x[0],t=x[2];let m='';
  if(t=='c'){if(!$$(`[name=${n}]:checked`,f).length)m='En az bir yetkinlik seç.'}
  else{const el=f.elements[n],v=el.value.trim();
   if(!v)m=t=='s'?'Bir seçenek seç.':'Bu alan zorunlu.';else if(t=='a'&&v.length<15)m='En az 15 karakter yaz.';else if(t=='t'&&v.length<2)m='En az 2 karakter yaz.';
   el.setAttribute('aria-invalid',!!m)}
  $('#'+k+n+'e').textContent=m;if(m&&!bad)bad=t=='c'?$(`[name=${n}]`,f):f.elements[n]});return bad};
 f.onsubmit=e=>{e.preventDefault();f.dataset.v=1;const b=chk();if(b){b.focus();return}
  // TODO: gerçek yayında burada form verisini bir uç noktaya (fetch) gönder.
  const nm=f.elements[k=='f0'?'name':'pn'].value.trim();
  f.innerHTML='<div class="ok" tabindex="-1"><h3 class="t"></h3><p class="mt-2">Form doğrulandı. Gönderim şu an demo modunda: veriler hiçbir yere iletilmiyor.</p><button class="btn bk mt-5" type="button" data-c>Kapat</button></div>';
  $('.ok .t',f).textContent=k=='f0'?`Teşekkürler, ${nm}.`:`${nm} değerlendirmeye hazır.`;$('.ok',f).focus()};
 ['input','change'].forEach(ev=>f.addEventListener(ev,()=>{if(f.dataset.v&&$('.er',f))chk()}));
});
</script>
</body>
</html>
"""

components.html(html_code, height=1000, scrolling=True)
