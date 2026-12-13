import os, shutil, html, urllib.parse, hashlib
ROOT = os.path.dirname(os.path.abspath(__file__))
DIST = os.path.join(ROOT, 'dist')
DOMAIN = 'https://beauteclinique.net.br'
WA = '5521978745145'
def ver(f):
    return hashlib.md5(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), f),'rb').read()).hexdigest()[:8]
VCSS, VJS = ver('site.css'), ver('site.js')
MAPS = 'https://g.page/r/CSmRhG-M6q4PEAE'
IG = 'https://www.instagram.com/beaute.cliniquerj/'
BOOK = 'https://www.simplesagenda.com.br/agendamento_m.php?id=83e20d879d9eba338ca64aa9b9cc1bf0'

T = {
 'pt': dict(path='/', lang='pt-BR', name='Português',
  title='Beauté Clinique | Estética Regenerativa na Tijuca, Rio de Janeiro',
  desc='Estética facial, harmonização facial e estética corporal na Tijuca. Atendimento individual com Bianca Rodrigues. Agende sua avaliação pelo WhatsApp.',
  nav=['Tratamentos','Sobre','Como funciona','Onde estamos'], cta_short='Agendar avaliação',
  ey_hero='Estética regenerativa · Tijuca, Rio de Janeiro',
  h1=('O cuidado que respeita a sua','essência.'),
  lead='Protocolos personalizados para rosto e corpo, com atendimento individual da Bianca Rodrigues.',
  cta='Agendar pelo WhatsApp', see='Ver tratamentos',
  st=[('61 avaliações no Google',), ('1 a 1','Atendimento individual'), ('Seg–Sáb','Tijuca · Rio de Janeiro')],
  mq=['Microagulhamento','Skinbooster','Botox','Bioestimulador de colágeno','Ultrassom microfocado','Fotona 4D','Drenagem linfática','Criolipólise'],
  ey_tr='Tratamentos', h_tr=('O que você quer','cuidar?'),
  p_tr='Cada pele, cada corpo e cada rotina pedem um caminho diferente. Na avaliação, montamos juntas o protocolo ideal para você.',
  tap='Toque em um tratamento para falar com a Bianca pelo WhatsApp.',
  ask='Perguntar sobre um tratamento',
  groups=[('Estética Facial',['Limpeza facial','PDRN','Microagulhamento','Peeling químico','Peeling de diamante','Radiofrequência facial','Skinbooster','Exossomos','Drenagem facial']),
          ('Harmonização Facial',['Botox','Bioestimulador de colágeno','Lipo de papada','Preenchimento facial','Ultrassom microfocado','Fotona 4D']),
          ('Estética Corporal',['Massagem modeladora','Drenagem linfática','Drenagem pós-operatória','Tratamento para gordura localizada','Tratamento para controle de peso','Tratamento para flacidez','Tratamento para celulite','Criolipólise','Ultrassom macrofocado'])],
  ey_ab='Quem cuida de você', quote='“Seu rosto merece um plano, não apenas um procedimento.”',
  bio=['A Beauté Clinique nasceu de um sonho: criar um espaço onde o cuidado com a beleza e a autoestima fosse vivido de forma leve, acolhedora e especial.', 'Nosso propósito é proporcionar experiências de cuidado que valorizem a individualidade, fortaleçam a autoestima e despertem a confiança, fazendo com que cada pessoa se sinta única, segura e bem cuidada. Acreditamos que a excelência está nos detalhes.', 'Valorizamos o atendimento humanizado, a elegância, o acolhimento, a ética, a confiança e o compromisso com a qualidade.', 'Cada pessoa é única e merece uma atenção individualizada. Por isso, desenvolvemos protocolos personalizados, de acordo com suas necessidades e objetivos, com acompanhamento de profissionais qualificados em cada etapa.', 'Mais do que procedimentos, oferecemos cuidado, afeto e uma experiência que respeita a individualidade de cada pessoa.'],
  role='Fundadora',
  ey_sp='Nosso espaço', h_sp=('Um espaço pensado','para você'), p_sp='Salas reservadas, ambiente calmo e atendimento sem pressa, na Tijuca.',
  alt_sp=['Sala de atendimento da Beauté Clinique','Corredor dos consultórios','Corredor da clínica'],
  ey_how='Como funciona', h_how=('Três passos,','no seu tempo'), start='Começar pela avaliação',
  steps=[('Avaliação','Conversamos sobre seus objetivos e avaliamos sua pele com calma.'),('Plano personalizado','Um protocolo pensado para você, com valores e número de sessões.'),('Acompanhamento','Acompanhamos sua evolução a cada sessão.')],
  rev='“Atendimento maravilhoso, ambiente acolhedor e profissionais super capacitadas.”', rev_by='Avaliação de cliente no Google', rev_all='Ver todas no Google', rev_n='61 avaliações no Google',
  ey_pr='Valores', h_pr=('Quanto','custa?'),
  p_pr='Cada protocolo é montado depois da avaliação, de acordo com o que você precisa. Mande uma mensagem e receba os valores pelo WhatsApp.', cta_pr='Consultar valores',
  ey_wh='Onde estamos', h_wh=('Na Tijuca,','perto de você'),
  l_addr='Endereço', l_hours='Horário', hours=('Seg a sex · 9h às 20h','Sábado · 9h às 14h'),
  dir='Como chegar', h_end=('Vamos cuidar','de você?'), p_end='Agende sua avaliação. Respondemos pelo WhatsApp.',
  alt_hero='Bianca Rodrigues, fundadora da Beauté Clinique', alt_ab='Bianca Rodrigues na Beauté Clinique', alt_rec='Recepção da Beauté Clinique',
  wa='Olá! Vi o site e quero agendar uma avaliação.', wa_pr='Olá! Vi o site e gostaria de saber os valores.', wa_sv='Olá! Vi o site e tenho interesse em {}.', wa_ask='Olá! Vi o site e tenho uma dúvida sobre um tratamento.',
  book='Agendar online', l_book='Agenda online', book2='Escolher horário',
  by='Site por', skip='Ir para o conteúdo', langl='Idioma'),
 'en': dict(path='/en/', lang='en', name='English',
  title='Beauté Clinique | Regenerative Aesthetics in Tijuca, Rio de Janeiro',
  desc='Facial aesthetics, facial harmonization and body treatments in Tijuca, Rio de Janeiro. One-to-one care with Bianca Rodrigues. Book your consultation on WhatsApp.',
  nav=['Treatments','About','How it works','Find us'], cta_short='Book a consultation',
  ey_hero='Regenerative aesthetics · Tijuca, Rio de Janeiro',
  h1=('Care that respects your','essence.'),
  lead='Personalized treatment plans for face and body, with one-to-one care from Bianca Rodrigues.',
  cta='Book on WhatsApp', see='See treatments',
  st=[('61 reviews on Google',), ('1 to 1','Individual care'), ('Mon–Sat','Tijuca · Rio de Janeiro')],
  mq=['Microneedling','Skinbooster','Botox','Collagen biostimulator','Micro-focused ultrasound','Fotona 4D','Lymphatic drainage','Cryolipolysis'],
  ey_tr='Treatments', h_tr=('What would you like to','care for?'),
  p_tr='Every skin, every body and every routine calls for a different path. At your consultation, we build the right plan for you together.',
  tap='Tap a treatment to message Bianca on WhatsApp.',
  ask='Ask about a treatment',
  groups=[('Facial aesthetics',['Deep facial cleansing','PDRN','Microneedling','Chemical peel','Diamond peel','Facial radiofrequency','Skinbooster','Exosomes','Facial lymphatic drainage']),
          ('Facial harmonization',['Botox','Collagen biostimulator','Double chin reduction','Dermal fillers','Micro-focused ultrasound','Fotona 4D']),
          ('Body aesthetics',['Sculpting massage','Lymphatic drainage','Post-surgery lymphatic drainage','Localized fat treatment','Weight management treatment','Skin laxity treatment','Cellulite treatment','Cryolipolysis','Macro-focused ultrasound'])],
  ey_ab='Who takes care of you', quote='“Your face deserves a plan, not just a procedure.”',
  bio=['Beauté Clinique was born from a dream: to create a space where caring for your beauty and self-esteem feels light, welcoming and special.', 'Our purpose is to offer care that values individuality, strengthens self-esteem and builds confidence, so that every person feels unique, safe and well looked after. We believe excellence lies in the details.', 'We value human, personal care, elegance, warmth, ethics, trust and a commitment to quality.', 'Every person is unique and deserves individual attention. That is why we create personalized protocols based on your needs and goals, with qualified professionals following you at every step.', 'More than procedures, we offer care, kindness and an experience that respects each person’s individuality.'],
  role='Founder',
  ey_sp='Our space', h_sp=('A space designed','for you'), p_sp='Private treatment rooms, a calm setting and unhurried care, in Tijuca.',
  alt_sp=['Treatment room at Beauté Clinique','Hallway to the treatment rooms','Clinic hallway'],
  ey_how='How it works', h_how=('Three steps,','at your pace'), start='Start with a consultation',
  steps=[('Consultation','We talk about your goals and take the time to assess your skin.'),('Personalized plan','A plan designed for you, with prices and number of sessions.'),('Follow-up','We follow your progress at every session.')],
  rev='“Atendimento maravilhoso, ambiente acolhedor e profissionais super capacitadas.”', rev_by='Client review on Google (in Portuguese)', rev_all='See all on Google', rev_n='61 reviews on Google',
  ey_pr='Prices', h_pr=('How much does it','cost?'),
  p_pr='Each plan is built after your consultation, according to what you need. Send a message and get the prices on WhatsApp.', cta_pr='Ask for prices',
  ey_wh='Find us', h_wh=('In Tijuca,','close to you'),
  l_addr='Address', l_hours='Hours', hours=('Mon–Fri · 9am to 8pm','Saturday · 9am to 2pm'),
  dir='Get directions', h_end=('Shall we take care','of you?'), p_end='Book your consultation. We reply on WhatsApp.',
  alt_hero='Bianca Rodrigues, founder of Beauté Clinique', alt_ab='Bianca Rodrigues at Beauté Clinique', alt_rec='Beauté Clinique reception',
  wa='Hello! I saw the website and would like to book a consultation.', wa_pr='Hello! I saw the website and would like to know the prices.', wa_sv='Hello! I saw the website and I’m interested in {}.', wa_ask='Hello! I saw the website and have a question about a treatment.',
  book='Book online', l_book='Online booking', book2='Pick a time (page in Portuguese)',
  by='Website by', skip='Skip to content', langl='Language'),
 'es': dict(path='/es/', lang='es', name='Español',
  title='Beauté Clinique | Estética Regenerativa en Tijuca, Río de Janeiro',
  desc='Estética facial, armonización facial y estética corporal en Tijuca, Río de Janeiro. Atención individual con Bianca Rodrigues. Reserva tu evaluación por WhatsApp.',
  nav=['Tratamientos','Sobre','Cómo funciona','Dónde estamos'], cta_short='Reservar evaluación',
  ey_hero='Estética regenerativa · Tijuca, Río de Janeiro',
  h1=('El cuidado que respeta tu','esencia.'),
  lead='Protocolos personalizados para rostro y cuerpo, con la atención individual de Bianca Rodrigues.',
  cta='Reservar por WhatsApp', see='Ver tratamientos',
  st=[('61 reseñas en Google',), ('1 a 1','Atención individual'), ('Lun–Sáb','Tijuca · Río de Janeiro')],
  mq=['Microagujas','Skinbooster','Bótox','Bioestimulador de colágeno','Ultrasonido microfocalizado','Fotona 4D','Drenaje linfático','Criolipólisis'],
  ey_tr='Tratamientos', h_tr=('¿Qué quieres','cuidar?'),
  p_tr='Cada piel, cada cuerpo y cada rutina piden un camino distinto. En la evaluación, armamos juntas el protocolo ideal para ti.',
  tap='Toca un tratamiento para escribirle a Bianca por WhatsApp.',
  ask='Preguntar por un tratamiento',
  groups=[('Estética facial',['Limpieza facial','PDRN','Microagujas','Peeling químico','Peeling de diamante','Radiofrecuencia facial','Skinbooster','Exosomas','Drenaje facial']),
          ('Armonización facial',['Bótox','Bioestimulador de colágeno','Reducción de papada','Relleno facial','Ultrasonido microfocalizado','Fotona 4D']),
          ('Estética corporal',['Masaje modelador','Drenaje linfático','Drenaje postoperatorio','Tratamiento para grasa localizada','Tratamiento para control de peso','Tratamiento para flacidez','Tratamiento para celulitis','Criolipólisis','Ultrasonido macrofocalizado'])],
  ey_ab='Quién te cuida', quote='“Tu rostro merece un plan, no solo un procedimiento.”',
  bio=['Beauté Clinique nació de un sueño: crear un espacio donde el cuidado de la belleza y la autoestima se viviera de forma ligera, acogedora y especial.', 'Nuestro propósito es ofrecer experiencias de cuidado que valoren la individualidad, fortalezcan la autoestima y despierten la confianza, para que cada persona se sienta única, segura y bien cuidada. Creemos que la excelencia está en los detalles.', 'Valoramos la atención humanizada, la elegancia, la calidez, la ética, la confianza y el compromiso con la calidad.', 'Cada persona es única y merece una atención individualizada. Por eso desarrollamos protocolos personalizados, según tus necesidades y objetivos, con el acompañamiento de profesionales cualificados en cada etapa.', 'Más que procedimientos, ofrecemos cuidado, afecto y una experiencia que respeta la individualidad de cada persona.'],
  role='Fundadora',
  ey_sp='Nuestro espacio', h_sp=('Un espacio pensado','para ti'), p_sp='Salas privadas, un ambiente tranquilo y atención sin prisa, en Tijuca.',
  alt_sp=['Sala de atención de Beauté Clinique','Pasillo de los consultorios','Pasillo de la clínica'],
  ey_how='Cómo funciona', h_how=('Tres pasos,','a tu ritmo'), start='Empezar por la evaluación',
  steps=[('Evaluación','Conversamos sobre tus objetivos y evaluamos tu piel con calma.'),('Plan personalizado','Un protocolo pensado para ti, con precios y número de sesiones.'),('Seguimiento','Acompañamos tu evolución en cada sesión.')],
  rev='“Atendimento maravilhoso, ambiente acolhedor e profissionais super capacitadas.”', rev_by='Reseña de una clienta en Google (en portugués)', rev_all='Ver todas en Google', rev_n='61 reseñas en Google',
  ey_pr='Precios', h_pr=('¿Cuánto','cuesta?'),
  p_pr='Cada protocolo se arma después de la evaluación, según lo que necesitas. Envía un mensaje y recibe los precios por WhatsApp.', cta_pr='Consultar precios',
  ey_wh='Dónde estamos', h_wh=('En Tijuca,','cerca de ti'),
  l_addr='Dirección', l_hours='Horario', hours=('Lun a vie · 9h a 20h','Sábado · 9h a 14h'),
  dir='Cómo llegar', h_end=('¿Te cuidamos','a ti?'), p_end='Reserva tu evaluación. Respondemos por WhatsApp.',
  alt_hero='Bianca Rodrigues, fundadora de Beauté Clinique', alt_ab='Bianca Rodrigues en Beauté Clinique', alt_rec='Recepción de Beauté Clinique',
  wa='¡Hola! Vi el sitio web y quiero reservar una evaluación.', wa_pr='¡Hola! Vi el sitio web y me gustaría saber los precios.', wa_sv='¡Hola! Vi el sitio web y me interesa: {}.', wa_ask='¡Hola! Vi el sitio web y tengo una duda sobre un tratamiento.',
  book='Reservar en línea', l_book='Reserva en línea', book2='Elegir horario (página en portugués)',
  by='Sitio por', skip='Ir al contenido', langl='Idioma'),
 'fr': dict(path='/fr/', lang='fr', name='Français',
  title='Beauté Clinique | Esthétique régénérative à Tijuca, Rio de Janeiro',
  desc='Esthétique du visage, harmonisation du visage et soins du corps à Tijuca, Rio de Janeiro. Accompagnement individuel avec Bianca Rodrigues. Prenez rendez-vous sur WhatsApp.',
  nav=['Soins','À propos','Comment ça marche','Nous trouver'], cta_short='Prendre rendez-vous',
  ey_hero='Esthétique régénérative · Tijuca, Rio de Janeiro',
  h1=('Des soins qui respectent votre','essence.'),
  lead='Des protocoles personnalisés pour le visage et le corps, avec l’accompagnement individuel de Bianca Rodrigues.',
  cta='Réserver sur WhatsApp', see='Voir les soins',
  st=[('61 avis sur Google',), ('1 à 1','Accompagnement individuel'), ('Lun–Sam','Tijuca · Rio de Janeiro')],
  mq=['Microneedling','Skinbooster','Botox','Biostimulateur de collagène','Ultrasons microfocalisés','Fotona 4D','Drainage lymphatique','Cryolipolyse'],
  ey_tr='Soins', h_tr=('De quoi voulez-vous','prendre soin ?'),
  p_tr='Chaque peau, chaque corps et chaque routine demandent un chemin différent. Lors de la consultation, nous construisons ensemble le protocole idéal pour vous.',
  tap='Touchez un soin pour écrire à Bianca sur WhatsApp.',
  ask='Poser une question sur un soin',
  groups=[('Esthétique du visage',['Nettoyage de peau','PDRN','Microneedling','Peeling chimique','Peeling au diamant','Radiofréquence visage','Skinbooster','Exosomes','Drainage lymphatique du visage']),
          ('Harmonisation du visage',['Botox','Biostimulateur de collagène','Réduction du double menton','Comblement du visage','Ultrasons microfocalisés','Fotona 4D']),
          ('Esthétique du corps',['Massage remodelant','Drainage lymphatique','Drainage post-opératoire','Traitement de la graisse localisée','Accompagnement du contrôle du poids','Traitement du relâchement cutané','Traitement de la cellulite','Cryolipolyse','Ultrasons macrofocalisés'])],
  ey_ab='Qui prend soin de vous', quote='« Votre visage mérite un plan, pas seulement un acte. »',
  bio=['Beauté Clinique est née d’un rêve : créer un lieu où prendre soin de sa beauté et de son estime de soi se vit de façon légère, chaleureuse et unique.', 'Notre mission est d’offrir des soins qui valorisent l’individualité, renforcent l’estime de soi et éveillent la confiance, pour que chaque personne se sente unique, en sécurité et bien entourée. Nous croyons que l’excellence se trouve dans les détails.', 'Nous attachons de l’importance à un accueil humain, à l’élégance, à la bienveillance, à l’éthique, à la confiance et à l’exigence de qualité.', 'Chaque personne est unique et mérite une attention individuelle. C’est pourquoi nous élaborons des protocoles personnalisés, selon vos besoins et vos objectifs, avec l’accompagnement de professionnels qualifiés à chaque étape.', 'Plus que des soins esthétiques, nous offrons de l’attention, de la tendresse et une expérience qui respecte l’individualité de chacun.'],
  role='Fondatrice',
  ey_sp='Notre espace', h_sp=('Un lieu pensé','pour vous'), p_sp='Des salles privées, une ambiance calme et des soins sans précipitation, à Tijuca.',
  alt_sp=['Salle de soins de Beauté Clinique','Couloir des cabinets','Couloir de la clinique'],
  ey_how='Comment ça marche', h_how=('Trois étapes,','à votre rythme'), start='Commencer par la consultation',
  steps=[('Consultation','Nous parlons de vos objectifs et évaluons votre peau en prenant le temps.'),('Plan personnalisé','Un protocole pensé pour vous, avec les tarifs et le nombre de séances.'),('Suivi','Nous suivons votre évolution à chaque séance.')],
  rev='“Atendimento maravilhoso, ambiente acolhedor e profissionais super capacitadas.”', rev_by='Avis d’une cliente sur Google (en portugais)', rev_all='Voir tous les avis sur Google', rev_n='61 avis sur Google',
  ey_pr='Tarifs', h_pr=('Combien','ça coûte ?'),
  p_pr='Chaque protocole est établi après la consultation, selon vos besoins. Envoyez un message et recevez les tarifs sur WhatsApp.', cta_pr='Demander les tarifs',
  ey_wh='Nous trouver', h_wh=('À Tijuca,','près de chez vous'),
  l_addr='Adresse', l_hours='Horaires', hours=('Lun–ven · 9h à 20h','Samedi · 9h à 14h'),
  dir='Itinéraire', h_end=('Et si nous prenions','soin de vous ?'), p_end='Prenez rendez-vous pour votre consultation. Nous répondons sur WhatsApp.',
  alt_hero='Bianca Rodrigues, fondatrice de Beauté Clinique', alt_ab='Bianca Rodrigues à Beauté Clinique', alt_rec='Accueil de Beauté Clinique',
  wa='Bonjour ! J’ai vu le site et je souhaite prendre rendez-vous pour une consultation.', wa_pr='Bonjour ! J’ai vu le site et j’aimerais connaître les tarifs.', wa_sv='Bonjour ! J’ai vu le site et j’aimerais en savoir plus sur : {}.', wa_ask='Bonjour ! J’ai vu le site et j’ai une question sur un soin.',
  book='Réserver en ligne', l_book='Réservation en ligne', book2='Choisir un horaire (page en portugais)',
  by='Site réalisé par', skip='Aller au contenu', langl='Langue'),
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
    GLOBE = '<svg width="16" height="16" viewBox="0 0 16 16" aria-hidden="true"><circle cx="8" cy="8" r="6.5" fill="none" stroke="currentColor" stroke-width="1.1"/><path d="M1.5 8h13M8 1.5c2 2.2 2 10.8 0 13M8 1.5c-2 2.2-2 10.8 0 13" fill="none" stroke="currentColor" stroke-width="1.1"/></svg>'
    CHEV = '<svg class="chev" width="10" height="10" viewBox="0 0 10 10" aria-hidden="true"><path d="M2 3.5l3 3 3-3" fill="none" stroke="currentColor" stroke-width="1.3"/></svg>'
    items = ''.join(f'<li><a href="{T[x]["path"]}" lang="{T[x]["lang"]}" hreflang="{T[x]["lang"]}"{CUR if x==k else ""}><span>{T[x]["name"]}</span><span class="cd" aria-hidden="true">{x.upper()}</span></a></li>' for x in T)
    langs = f'<details class="lang"><summary>{GLOBE}<span class="vh">{e(t["langl"])}: {T[k]["name"]} </span><span aria-hidden="true">{k.upper()}</span><span class="vh">({k.upper()})</span>{CHEV}</summary><ul>{items}</ul></details>'
    mq = ''.join(f'<span>{e(m)}</span><span class="st">✦</span>' for m in t['mq'])
    def chips(lst): return ''.join(f'<li><a class="chip" href="{e(wa(t["wa_sv"].format(x)))}" target="_blank" rel="noopener" data-wa>{e(x)}{ARROW}</a></li>' for x in lst)
    rows = ''.join(f'<div class="row" data-r><span class="n" aria-hidden="true">0{i+1}</span><div class="rt"><h3 class="serif rn">{e(n)}</h3><ul class="chips">{chips(lst)}</ul></div></div>' for i,(n,lst) in enumerate(t['groups']))
    sp = ''.join(f'<figure class="zoom g{i+1}" data-r><img src="{A}{f}-600.webp" srcset="{A}{f}-600.webp 600w, {A}{f}-{big}.webp {big}w" sizes="(min-width:960px) 340px, 90vw" alt="{e(a)}" width="{big}" height="{hh}" loading="lazy"></figure>' for i,(f,big,hh,a) in enumerate(zip(['sala','recepcao2'],[1000,1013],[1333,1448],[t['alt_sp'][0],t['alt_rec']])))
    steps = ''.join(f'<div class="step" data-r><span class="serif sn" aria-hidden="true">0{i+1}</span><h3 class="serif">{e(n)}</h3><p>{e(d)}</p></div>' for i,(n,d) in enumerate(t['steps']))
    ids = ['tratamentos','sobre','como','onde']
    nav = ''.join(f'<a href="#{i}">{e(n)}</a>' for i,n in zip(ids,t['nav']))
    ld = '{"@context":"https://schema.org","@type":"BeautySalon","name":"Beauté Clinique Estética Regenerativa","url":"%s%s","image":"%s/assets/og.jpg","telephone":"+55 21 97874-5145","address":{"@type":"PostalAddress","streetAddress":"Rua Conde de Bonfim, 297 - sala 205","addressLocality":"Rio de Janeiro","addressRegion":"RJ","postalCode":"20520-051","addressCountry":"BR"},"geo":{"@type":"GeoCoordinates","latitude":-22.9235249,"longitude":-43.2310891},"openingHours":["Mo-Fr 09:00-20:00","Sa 09:00-14:00"],"sameAs":["%s"]}' % (DOMAIN, t['path'], DOMAIN, IG)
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
<link rel="preload" href="{A}fonts/newsreader-latin-300-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" as="image" href="{A}bianca-hero-700.webp" imagesrcset="{A}bianca-hero-700.webp 700w, {A}bianca-hero-1100.webp 1100w" imagesizes="(min-width:960px) 520px, 86vw">
<link rel="stylesheet" href="{A}site.css?v={VCSS}">
<script>document.documentElement.classList.add('js')</script>
<script type="application/ld+json">{ld}</script>
</head>
<body>
<a class="skip" href="#main">{e(t['skip'])}</a>
<header class="hd wrap">
<a class="logo" href="{t['path']}" aria-label="Beauté Clinique"><img src="{A}monograma.svg" alt="" width="32" height="60"><img src="{A}wordmark.svg" alt="" width="212" height="28"></a>
<nav class="nav" aria-label="Menu">{nav}</nav>
<div class="hr"><nav aria-label="{e(t['langl'])}">{langs}</nav><a class="ghost" href="{e(wa(t['wa']))}" target="_blank" rel="noopener" data-wa>{e(t['cta_short'])}</a></div>
</header>
<main id="main">
<section class="hero wrap">
<div class="ht">
<p class="ey up d1">{e(t['ey_hero'])}</p>
{h(t['h1'],'h1','up d2')}
<p class="lead up d3">{e(t['lead'])}</p>
<div class="acts up d3">{btn(t['cta'], wa(t['wa']))}<a class="lnk" href="{BOOK}" target="_blank" rel="noopener">{e(t['book'])}</a></div>
<div class="stats up d4">
<div><span class="serif big">5,0 <span class="stars" aria-hidden="true">★★★★★</span></span><span>{e(t['st'][0][0])}</span></div>
<div><span class="serif big">{e(t['st'][1][0])}</span><span>{e(t['st'][1][1])}</span></div>
<div><span class="serif big">{e(t['st'][2][0])}</span><span>{e(t['st'][2][1])}</span></div>
</div>
</div>
<div class="hv up d2">
<div class="frame"></div>
<div class="arch"><img src="{A}bianca-hero-700.webp" srcset="{A}bianca-hero-700.webp 700w, {A}bianca-hero-1100.webp 1100w" sizes="(min-width:960px) 520px, 86vw" alt="{e(t['alt_hero'])}" width="1100" height="1650" fetchpriority="high"></div>
<div class="badge" aria-hidden="true"><svg viewBox="0 0 148 148"><defs><path id="c" d="M74 74m-56 0a56 56 0 1 1 112 0a56 56 0 1 1-112 0"/></defs><text><textPath href="#c" textLength="348" lengthAdjust="spacing">ESTÉTICA REGENERATIVA · TIJUCA · RIO DE JANEIRO ·</textPath></text></svg><img src="{A}diamante.svg" alt="" width="34" height="28"></div>
</div>
</section>
<div class="mq" aria-hidden="true"><div class="serif">{mq}{mq}</div></div>
<section id="tratamentos" class="tr wrap">
<div class="trh" data-r><p class="ey">{e(t['ey_tr'])}</p>{h(t['h_tr'])}<p class="body">{e(t['p_tr'])}</p><p class="tap">{e(t['tap'])}</p><a class="lnk" href="{e(wa(t['wa_ask']))}" target="_blank" rel="noopener" data-wa>{e(t['ask'])}</a></div>
<div class="rows">{rows}</div>
</section>
<section id="sobre" class="ab">
<div class="wrap abg">
<div class="abp" data-r><div class="frame2"></div><div class="zoom"><img src="{A}bianca-espelho-800.webp" alt="{e(t['alt_ab'])}" width="800" height="1067" loading="lazy"></div></div>
<div class="abt" data-r><p class="ey">{e(t['ey_ab'])}</p><p class="serif quote">{e(t['quote'])}</p><div class="bio">{''.join(f'<p class="body">{e(x)}</p>' for x in t['bio'])}</div>
<div class="sig"><img src="{A}monograma.svg" alt="" width="30" height="56"><div><span class="serif">Bianca Rodrigues</span><span class="role">{e(t['role'])}</span></div></div></div>
</div>
</section>
<section class="sp wrap">
<div class="sph" data-r><p class="ey">{e(t['ey_sp'])}</p>{h(t['h_sp'])}<p class="body">{e(t['p_sp'])}</p></div>
<div class="spg">{sp}</div>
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
<div class="whp zoom" data-r><img src="{A}bianca-sentada-600.webp" srcset="{A}bianca-sentada-600.webp 600w, {A}bianca-sentada-1000.webp 1000w" sizes="(min-width:960px) 460px, 90vw" alt="{e(t['alt_ab'])}" width="1000" height="1500" loading="lazy"></div>
<div class="wht" data-r><p class="ey">{e(t['ey_wh'])}</p>{h(t['h_wh'])}
<dl><div><dt>{e(t['l_addr'])}</dt><dd>Rua Conde de Bonfim, 297 – sala 205<br>Tijuca, Rio de Janeiro</dd></div><div><dt>{e(t['l_hours'])}</dt><dd>{e(t['hours'][0])}<br>{e(t['hours'][1])}</dd></div><div><dt>{e(t['l_book'])}</dt><dd><a href="{BOOK}" target="_blank" rel="noopener">{e(t['book2'])}</a></dd></div><div><dt>WhatsApp</dt><dd><a href="{e(wa(t['wa']))}" target="_blank" rel="noopener" data-wa>(21) 97874-5145</a></dd></div></dl>
<div class="lk"><a class="lnk" href="{MAPS}" target="_blank" rel="noopener">{e(t['dir'])}</a><a class="lnk" href="{IG}" target="_blank" rel="noopener">Instagram</a></div></div>
</section>
<section class="end">
<img class="dia2" src="{A}diamante.svg" alt="" width="120" height="100" loading="lazy">
<div class="wrap" data-r><img src="{A}monograma.svg" alt="" width="48" height="90">{h(t['h_end'])}<p>{e(t['p_end'])}</p>{btn(t['cta'], wa(t['wa']), 'light')}<a class="lnk" href="{BOOK}" target="_blank" rel="noopener">{e(t['book'])}</a></div>
</section>
</main>
<footer class="ft">
<div class="wrap">
<div class="ftt"><div class="logo"><img src="{A}monograma.svg" alt="" width="36" height="68"><img src="{A}wordmark-claro.svg" alt="Beauté Clinique" width="240" height="31"></div>
<div class="ftc"><p>Rua Conde de Bonfim, 297 – sala 205<br>Tijuca, Rio de Janeiro</p><p>(21) 97874-5145<br><a href="{IG}" target="_blank" rel="noopener">@beaute.cliniquerj</a></p><p>{e(t['hours'][0])}<br>{e(t['hours'][1])}</p></div></div>
<div class="ftb"><p>Beauté Clinique Estética Regenerativa · CNPJ 49.693.113/0001-09</p><p>{e(t['by'])} <a href="https://sparehourlabs.com" target="_blank" rel="noopener">Spare Hour Labs</a></p></div>
</div>
</footer>
<div class="bar" role="region" aria-label="WhatsApp"><a class="btn" href="{e(wa(t['wa']))}" target="_blank" rel="noopener" data-wa>{e(t['cta'])}<i>{ARROW}</i></a></div>
<script src="{A}site.js?v={VJS}" defer></script>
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
HERE = os.path.dirname(os.path.abspath(__file__))
for f in ('site.css', 'site.js'):
    shutil.copy(os.path.join(HERE, f), os.path.join(DIST, 'assets', f))
print('built', list(T))
