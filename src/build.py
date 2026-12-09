import os, shutil, html, urllib.parse
ROOT = os.path.dirname(os.path.abspath(__file__))
DIST = os.path.join(ROOT, 'dist')
DOMAIN = 'https://beauteclinique.net.br'
WA = '5521978745145'
MAPS = 'https://g.page/r/CSmRhG-M6q4PEAE'
IG = 'https://www.instagram.com/beaute.cliniquerj/'

T = {
 'pt': dict(path='/', lang='pt-BR', name='Português',
  title='Beauté Clinique | Estética Regenerativa na Tijuca, Rio de Janeiro',
  desc='Protocolos personalizados para rosto, corpo e cabelo na Tijuca. Atendimento individual. Agende sua avaliação pelo WhatsApp.',
  nav=['Tratamentos','Sobre','Como funciona','Onde estamos'], cta_short='Agendar avaliação',
  ey_hero='Estética regenerativa · Tijuca, Rio de Janeiro',
  h1=('O cuidado que respeita a sua','essência.'),
  lead='Protocolos personalizados para rosto, corpo e cabelo, com atendimento individual da Bianca Rodrigues.',
  cta='Agendar pelo WhatsApp', see='Ver tratamentos',
  st=[('61 avaliações no Google',), ('1 a 1','Atendimento individual'), ('Seg–Sáb','9h às 20h · Tijuca')],
  mq=['Microagulhamento','Peeling químico','Ultrassom microfocado','Limpeza de pele','Drenagem linfática','Massagem modeladora','Massagem relaxante','Terapia capilar'],
  ey_tr='Tratamentos', h_tr=('O que você quer','cuidar?'),
  p_tr='Cada pele, cada corpo e cada rotina pedem um caminho diferente. Na avaliação, montamos juntas o protocolo ideal para você.',
  ask='Perguntar sobre um tratamento',
  rows=[('Rosto','Microagulhamento · Peeling químico · Ultrassom microfocado · Limpeza de pele'),('Corpo','Drenagem linfática · Massagem modeladora · Massagem relaxante'),('Cabelo','Terapia capilar')],
  ey_ab='Quem cuida de você', quote='“Seu rosto merece um plano, não apenas um procedimento.”',
  bio='A Beauté Clinique nasceu de um sonho da Bianca: criar um espaço onde cuidar de si seja leve, acolhedor e sem pressa. Aqui, cada atendimento começa com uma conversa e um plano feito para você, não com um procedimento pronto. A Bianca acompanha de perto cada etapa, do início ao fim.',
  role='Fundadora',
  ey_how='Como funciona', h_how=('Três passos,','no seu tempo'), start='Começar pela avaliação',
  steps=[('Avaliação','Conversamos sobre seus objetivos e avaliamos sua pele com calma.'),('Plano personalizado','Um protocolo pensado para você, com valores e número de sessões.'),('Acompanhamento','Acompanhamos sua evolução a cada sessão.')],
  rev='“Atendimento maravilhoso, ambiente acolhedor e profissionais super capacitadas.”', rev_by='Avaliação de cliente no Google', rev_all='Ver todas no Google', rev_n='61 avaliações no Google',
  ey_pr='Valores', h_pr=('Quanto','custa?'),
  p_pr='Cada protocolo é montado depois da avaliação, de acordo com o que você precisa. Mande uma mensagem e receba os valores pelo WhatsApp.', cta_pr='Consultar valores',
  ey_wh='Onde estamos', h_wh=('Na Tijuca,','perto de você'),
  l_addr='Endereço', l_hours='Horário', hours='Segunda a sábado · 9h às 20h', hours2=('Segunda a sábado','9h às 20h'),
  dir='Como chegar', h_end=('Vamos cuidar','de você?'), p_end='Agende sua avaliação. Respondemos pelo WhatsApp.',
  alt_hero='Bianca Rodrigues, fundadora da Beauté Clinique', alt_ab='Bianca Rodrigues na Beauté Clinique', alt_rec='Recepção da Beauté Clinique',
  wa='Olá! Vi o site e quero agendar uma avaliação.', wa_pr='Olá! Vi o site e gostaria de saber os valores.', wa_tr='Olá! Vi o site e quero saber mais sobre os tratamentos de {}.', wa_ask='Olá! Vi o site e tenho uma dúvida sobre um tratamento.',
  by='Site por', sug='', skip='Ir para o conteúdo', langl='Idioma'),
 'en': dict(path='/en/', lang='en', name='English',
  title='Beauté Clinique | Regenerative Aesthetics in Tijuca, Rio de Janeiro',
  desc='Personalized face, body and hair treatments in Tijuca, Rio de Janeiro. One-to-one care. Book your consultation on WhatsApp.',
  nav=['Treatments','About','How it works','Find us'], cta_short='Book a consultation',
  ey_hero='Regenerative aesthetics · Tijuca, Rio de Janeiro',
  h1=('Care that respects your','essence.'),
  lead='Personalized treatment plans for face, body and hair, with one-to-one care from Bianca Rodrigues.',
  cta='Book on WhatsApp', see='See treatments',
  st=[('61 reviews on Google',), ('1 to 1','Individual care'), ('Mon–Sat','9am to 8pm · Tijuca')],
  mq=['Microneedling','Chemical peel','Micro-focused ultrasound','Deep skin cleansing','Lymphatic drainage','Sculpting massage','Relaxing massage','Hair therapy'],
  ey_tr='Treatments', h_tr=('What would you like to','care for?'),
  p_tr='Every skin, every body and every routine calls for a different path. At your consultation, we build the right plan for you together.',
  ask='Ask about a treatment',
  rows=[('Face','Microneedling · Chemical peel · Micro-focused ultrasound · Deep skin cleansing'),('Body','Lymphatic drainage · Sculpting massage · Relaxing massage'),('Hair','Hair therapy')],
  ey_ab='Who takes care of you', quote='“Your face deserves a plan, not just a procedure.”',
  bio='Beauté Clinique was born from Bianca’s dream: a place where taking care of yourself feels light, welcoming and unhurried. Here, every visit starts with a conversation and a plan made for you, not a ready-made procedure. Bianca follows each step closely, from start to finish.',
  role='Founder',
  ey_how='How it works', h_how=('Three steps,','at your pace'), start='Start with a consultation',
  steps=[('Consultation','We talk about your goals and take the time to assess your skin.'),('Personalized plan','A plan designed for you, with prices and number of sessions.'),('Follow-up','We follow your progress at every session.')],
  rev='“Atendimento maravilhoso, ambiente acolhedor e profissionais super capacitadas.”', rev_by='Client review on Google (in Portuguese)', rev_all='See all on Google', rev_n='61 reviews on Google',
  ey_pr='Prices', h_pr=('How much does it','cost?'),
  p_pr='Each plan is built after your consultation, according to what you need. Send a message and get the prices on WhatsApp.', cta_pr='Ask for prices',
  ey_wh='Find us', h_wh=('In Tijuca,','close to you'),
  l_addr='Address', l_hours='Hours', hours='Monday to Saturday · 9am to 8pm', hours2=('Monday to Saturday','9am to 8pm'),
  dir='Get directions', h_end=('Shall we take care','of you?'), p_end='Book your consultation. We reply on WhatsApp.',
  alt_hero='Bianca Rodrigues, founder of Beauté Clinique', alt_ab='Bianca Rodrigues at Beauté Clinique', alt_rec='Beauté Clinique reception',
  wa='Hello! I saw the website and would like to book a consultation.', wa_pr='Hello! I saw the website and would like to know the prices.', wa_tr='Hello! I saw the website and would like to know more about the {} treatments.', wa_ask='Hello! I saw the website and have a question about a treatment.',
  by='Website by', sug='View this page in English?', skip='Skip to content', langl='Language'),
 'es': dict(path='/es/', lang='es', name='Español',
  title='Beauté Clinique | Estética Regenerativa en Tijuca, Río de Janeiro',
  desc='Tratamientos personalizados para rostro, cuerpo y cabello en Tijuca, Río de Janeiro. Atención individual. Reserva tu evaluación por WhatsApp.',
  nav=['Tratamientos','Sobre','Cómo funciona','Dónde estamos'], cta_short='Reservar evaluación',
  ey_hero='Estética regenerativa · Tijuca, Río de Janeiro',
  h1=('El cuidado que respeta tu','esencia.'),
  lead='Protocolos personalizados para rostro, cuerpo y cabello, con la atención individual de Bianca Rodrigues.',
  cta='Reservar por WhatsApp', see='Ver tratamientos',
  st=[('61 reseñas en Google',), ('1 a 1','Atención individual'), ('Lun–Sáb','9h a 20h · Tijuca')],
  mq=['Microagujas','Peeling químico','Ultrasonido microfocalizado','Limpieza facial','Drenaje linfático','Masaje modelador','Masaje relajante','Terapia capilar'],
  ey_tr='Tratamientos', h_tr=('¿Qué quieres','cuidar?'),
  p_tr='Cada piel, cada cuerpo y cada rutina piden un camino distinto. En la evaluación, armamos juntas el protocolo ideal para ti.',
  ask='Preguntar por un tratamiento',
  rows=[('Rostro','Microagujas · Peeling químico · Ultrasonido microfocalizado · Limpieza facial'),('Cuerpo','Drenaje linfático · Masaje modelador · Masaje relajante'),('Cabello','Terapia capilar')],
  ey_ab='Quién te cuida', quote='“Tu rostro merece un plan, no solo un procedimiento.”',
  bio='Beauté Clinique nació de un sueño de Bianca: crear un espacio donde cuidarse sea ligero, acogedor y sin prisa. Aquí, cada atención empieza con una conversación y un plan hecho para ti, no con un procedimiento estándar. Bianca acompaña de cerca cada etapa, de principio a fin.',
  role='Fundadora',
  ey_how='Cómo funciona', h_how=('Tres pasos,','a tu ritmo'), start='Empezar por la evaluación',
  steps=[('Evaluación','Conversamos sobre tus objetivos y evaluamos tu piel con calma.'),('Plan personalizado','Un protocolo pensado para ti, con precios y número de sesiones.'),('Seguimiento','Acompañamos tu evolución en cada sesión.')],
  rev='“Atendimento maravilhoso, ambiente acolhedor e profissionais super capacitadas.”', rev_by='Reseña de una clienta en Google (en portugués)', rev_all='Ver todas en Google', rev_n='61 reseñas en Google',
  ey_pr='Precios', h_pr=('¿Cuánto','cuesta?'),
  p_pr='Cada protocolo se arma después de la evaluación, según lo que necesitas. Envía un mensaje y recibe los precios por WhatsApp.', cta_pr='Consultar precios',
  ey_wh='Dónde estamos', h_wh=('En Tijuca,','cerca de ti'),
  l_addr='Dirección', l_hours='Horario', hours='Lunes a sábado · 9h a 20h', hours2=('Lunes a sábado','9h a 20h'),
  dir='Cómo llegar', h_end=('¿Te cuidamos','a ti?'), p_end='Reserva tu evaluación. Respondemos por WhatsApp.',
  alt_hero='Bianca Rodrigues, fundadora de Beauté Clinique', alt_ab='Bianca Rodrigues en Beauté Clinique', alt_rec='Recepción de Beauté Clinique',
  wa='¡Hola! Vi el sitio web y quiero reservar una evaluación.', wa_pr='¡Hola! Vi el sitio web y me gustaría saber los precios.', wa_tr='¡Hola! Vi el sitio web y quiero saber más sobre los tratamientos de {}.', wa_ask='¡Hola! Vi el sitio web y tengo una duda sobre un tratamiento.',
  by='Sitio por', sug='¿Ver esta página en español?', skip='Ir al contenido', langl='Idioma'),
}

e = html.escape
CUR = ' aria-current="true"'
def wa(msg): return f'https://wa.me/{WA}?text={urllib.parse.quote(msg)}'
ARROW = '<svg width="14" height="14" viewBox="0 0 14 14" aria-hidden="true"><path d="M2 7h10M8 3l4 4-4 4" fill="none" stroke="currentColor" stroke-width="1.4"/></svg>'
def btn(label, href, cls=''): return f'<a class="btn {cls}" href="{e(href)}" target="_blank" rel="noopener" data-wa>{e(label)}<i>{ARROW}</i></a>'
def h(parts, tag='h2', cls=''): return f'<{tag} class="serif {cls}">{e(parts[0])} <em>{e(parts[1])}</em></{tag}>'

def page(k):
    t = T[k]; A = '/assets/'
    alts = ''.join(f'<link rel="alternate" hreflang="{T[x]["lang"]}" href="{DOMAIN}{T[x]["path"]}">' for x in T) + f'<link rel="alternate" hreflang="x-default" href="{DOMAIN}/">'
    langs = ''.join(f'<a href="{T[x]["path"]}" lang="{T[x]["lang"]}" hreflang="{T[x]["lang"]}"{CUR if x==k else ""} title="{T[x]["name"]}">{x.upper()}</a>' for x in T)
    mq = ''.join(f'<span>{e(m)}</span><span class="st">✦</span>' for m in t['mq'])
    rows = ''.join(f'<a class="row" data-r href="{e(wa(t["wa_tr"].format(n.lower())))}" target="_blank" rel="noopener" data-wa><span class="n">0{i+1}</span><span class="rt"><span class="serif rn">{e(n)}</span><span class="rd">{e(d)}</span></span><b>{ARROW}</b></a>' for i,(n,d) in enumerate(t['rows']))
    steps = ''.join(f'<div class="step" data-r><span class="serif sn" aria-hidden="true">0{i+1}</span><h3 class="serif">{e(n)}</h3><p>{e(d)}</p></div>' for i,(n,d) in enumerate(t['steps']))
    ids = ['tratamentos','sobre','como','onde']
    nav = ''.join(f'<a href="#{i}">{e(n)}</a>' for i,n in zip(ids,t['nav']))
    ld = '{"@context":"https://schema.org","@type":"BeautySalon","name":"Beauté Clinique Estética Regenerativa","url":"%s%s","image":"%s/assets/og.jpg","telephone":"+55 21 97874-5145","address":{"@type":"PostalAddress","streetAddress":"Rua Conde de Bonfim, 297 - sala 205","addressLocality":"Rio de Janeiro","addressRegion":"RJ","postalCode":"20520-051","addressCountry":"BR"},"geo":{"@type":"GeoCoordinates","latitude":-22.9235249,"longitude":-43.2310891},"sameAs":["%s"]}' % (DOMAIN, t['path'], DOMAIN, IG)
    return f'''<!doctype html>
<html lang="{t['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(t['title'])}</title>
<meta name="description" content="{e(t['desc'])}">
<link rel="canonical" href="{DOMAIN}{t['path']}">
{alts}
<meta property="og:type" content="website"><meta property="og:title" content="{e(t['title'])}"><meta property="og:description" content="{e(t['desc'])}"><meta property="og:url" content="{DOMAIN}{t['path']}"><meta property="og:image" content="{DOMAIN}/assets/og.jpg"><meta property="og:locale" content="{t['lang'].replace('-','_')}">
<meta name="theme-color" content="#F7F2EC">
<link rel="icon" href="{A}favicon.svg" type="image/svg+xml">
<link rel="preload" href="{A}fonts/cormorant-garamond-latin-300-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" as="image" href="{A}bianca-hero-700.webp" imagesrcset="{A}bianca-hero-700.webp 700w, {A}bianca-hero-1100.webp 1100w" imagesizes="(min-width:960px) 520px, 86vw">
<link rel="stylesheet" href="{A}site.css">
<script>document.documentElement.classList.add('js')</script>
<script type="application/ld+json">{ld}</script>
</head>
<body>
<a class="skip" href="#main">{e(t['skip'])}</a>
<div class="sug" id="sug" role="region" aria-label="{e(t['langl'])}" hidden></div>
<header class="hd wrap">
<a class="logo" href="{t['path']}" aria-label="Beauté Clinique"><img src="{A}monograma.svg" alt="" width="32" height="60"><img src="{A}wordmark.svg" alt="" width="212" height="28"></a>
<nav class="nav" aria-label="Menu">{nav}</nav>
<div class="hr"><nav class="lang" aria-label="{e(t['langl'])}">{langs}</nav><a class="ghost" href="{e(wa(t['wa']))}" target="_blank" rel="noopener" data-wa>{e(t['cta_short'])}</a></div>
</header>
<main id="main">
<section class="hero wrap">
<div class="ht">
<p class="ey up d1">{e(t['ey_hero'])}</p>
{h(t['h1'],'h1','up d2')}
<p class="lead up d3">{e(t['lead'])}</p>
<div class="acts up d3">{btn(t['cta'], wa(t['wa']))}<a class="lnk plain" href="#tratamentos">{e(t['see'])}</a></div>
<div class="stats up d4">
<div><span class="serif big">5,0 <span class="stars" aria-hidden="true">★★★★★</span></span><span>{e(t['st'][0][0])}</span></div>
<div><span class="serif big">{e(t['st'][1][0])}</span><span>{e(t['st'][1][1])}</span></div>
<div><span class="serif big">{e(t['st'][2][0])}</span><span>{e(t['st'][2][1])}</span></div>
</div>
</div>
<div class="hv up d2">
<div class="frame"></div>
<div class="arch"><img src="{A}bianca-hero-700.webp" srcset="{A}bianca-hero-700.webp 700w, {A}bianca-hero-1100.webp 1100w" sizes="(min-width:960px) 520px, 86vw" alt="{e(t['alt_hero'])}" width="1100" height="1650" fetchpriority="high"></div>
<div class="badge" aria-hidden="true"><svg viewBox="0 0 148 148"><defs><path id="c" d="M74 74m-56 0a56 56 0 1 1 112 0a56 56 0 1 1-112 0"/></defs><text><textPath href="#c">ESTÉTICA REGENERATIVA · TIJUCA · RIO DE JANEIRO ·</textPath></text></svg><img src="{A}diamante.svg" alt="" width="34" height="28"></div>
<div class="mini"><img src="{A}recepcao-600.webp" alt="{e(t['alt_rec'])}" width="600" height="800" loading="lazy"></div>
</div>
</section>
<div class="mq" aria-hidden="true"><div class="serif">{mq}{mq}</div></div>
<section id="tratamentos" class="tr wrap">
<div class="trh" data-r><p class="ey">{e(t['ey_tr'])}</p>{h(t['h_tr'])}<p class="body">{e(t['p_tr'])}</p><a class="lnk" href="{e(wa(t['wa_ask']))}" target="_blank" rel="noopener" data-wa>{e(t['ask'])}</a></div>
<div class="rows">{rows}</div>
</section>
<section id="sobre" class="ab">
<div class="wrap abg">
<div class="abp" data-r><div class="frame2"></div><div class="zoom"><img src="{A}bianca-espelho-800.webp" alt="{e(t['alt_ab'])}" width="800" height="1067" loading="lazy"></div></div>
<div class="abt" data-r><p class="ey">{e(t['ey_ab'])}</p><p class="serif quote">{e(t['quote'])}</p><p class="body">{e(t['bio'])}</p>
<div class="sig"><img src="{A}monograma.svg" alt="" width="30" height="56"><div><span class="serif">Bianca Rodrigues</span><span class="role">{e(t['role'])}</span></div></div></div>
</div>
</section>
<section id="como" class="how wrap">
<div class="howh" data-r><div><p class="ey">{e(t['ey_how'])}</p>{h(t['h_how'])}</div><a class="lnk" href="{e(wa(t['wa']))}" target="_blank" rel="noopener" data-wa>{e(t['start'])}</a></div>
<div class="steps">{steps}</div>
</section>
<section class="pf">
<div class="wrap pfg">
<div class="card rv" data-r><div class="score"><span class="serif">5,0</span><div><span class="stars" aria-hidden="true">★★★★★</span><span>{e(t['rev_n'])}</span></div></div><p class="serif rq" lang="pt-BR">{e(t['rev'])}</p><p class="by">{e(t['rev_by'])}</p><a class="lnk" href="{MAPS}" target="_blank" rel="noopener">{e(t['rev_all'])}</a></div>
<div class="card pr" data-r><img class="dia" src="{A}diamante.svg" alt="" width="240" height="200" loading="lazy"><p class="ey">{e(t['ey_pr'])}</p>{h(t['h_pr'])}<p class="body">{e(t['p_pr'])}</p>{btn(t['cta_pr'], wa(t['wa_pr']), 'light')}</div>
</div>
</section>
<section id="onde" class="wh wrap">
<div class="whp zoom" data-r><img src="{A}recepcao-1086.webp" srcset="{A}recepcao-600.webp 600w, {A}recepcao-1086.webp 1086w" sizes="(min-width:960px) 460px, 90vw" alt="{e(t['alt_rec'])}" width="1086" height="1448" loading="lazy"></div>
<div class="wht" data-r><p class="ey">{e(t['ey_wh'])}</p>{h(t['h_wh'])}
<dl><div><dt>{e(t['l_addr'])}</dt><dd>Rua Conde de Bonfim, 297 – sala 205<br>Tijuca, Rio de Janeiro</dd></div><div><dt>{e(t['l_hours'])}</dt><dd>{e(t['hours'])}</dd></div><div><dt>WhatsApp</dt><dd><a href="{e(wa(t['wa']))}" target="_blank" rel="noopener" data-wa>(21) 97874-5145</a></dd></div></dl>
<div class="lk"><a class="lnk" href="{MAPS}" target="_blank" rel="noopener">{e(t['dir'])}</a><a class="lnk" href="{IG}" target="_blank" rel="noopener">Instagram</a></div></div>
</section>
<section class="end">
<img class="dia2" src="{A}diamante.svg" alt="" width="120" height="100" loading="lazy">
<div class="wrap" data-r><img src="{A}monograma.svg" alt="" width="48" height="90">{h(t['h_end'])}<p>{e(t['p_end'])}</p>{btn(t['cta'], wa(t['wa']), 'light')}</div>
</section>
</main>
<footer class="ft">
<div class="wrap">
<div class="ftt"><div class="logo"><img src="{A}monograma.svg" alt="" width="36" height="68"><img src="{A}wordmark-claro.svg" alt="Beauté Clinique" width="240" height="31"></div>
<div class="ftc"><p>Rua Conde de Bonfim, 297 – sala 205<br>Tijuca, Rio de Janeiro</p><p>(21) 97874-5145<br><a href="{IG}" target="_blank" rel="noopener">@beaute.cliniquerj</a></p><p>{e(t['hours2'][0])}<br>{e(t['hours2'][1])}</p></div></div>
<div class="ftb"><p>Beauté Clinique Estética Regenerativa · CNPJ 49.693.113/0001-09</p><p>{e(t['by'])} <a href="https://sparehourlabs.com" target="_blank" rel="noopener">Spare Hour Labs</a></p></div>
</div>
</footer>
<div class="bar" role="region" aria-label="WhatsApp"><a class="btn" href="{e(wa(t['wa']))}" target="_blank" rel="noopener" data-wa>{e(t['cta'])}<i>{ARROW}</i></a></div>
<script>window.BC={{k:"{k}",sug:{{en:["{T['en']['sug']}","/en/","English"],es:["{T['es']['sug']}","/es/","Español"]}}}}</script>
<script src="{A}site.js" defer></script>
</body>
</html>'''

for k in T:
    d = os.path.join(DIST, T[k]['path'].strip('/'))
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w').write(page(k))
urls = ''.join(f'<url><loc>{DOMAIN}{T[k]["path"]}</loc></url>' for k in T)
open(os.path.join(DIST,'sitemap.xml'),'w').write(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>')
open(os.path.join(DIST,'robots.txt'),'w').write(f'User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n')
open(os.path.join(DIST,'_headers'),'w').write('/assets/*\n  Cache-Control: public, max-age=2592000\n/*\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n')
print('built', list(T))
