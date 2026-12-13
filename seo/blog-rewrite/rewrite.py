import re,json,html,sys,os,importlib.util
import os; R=os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..'))+'/'
DATE='2026-12-13'
LANGS=['uk','en','de','fr','ru']
SPECIAL={('suno-streaming-ai-spam','uk'):'suno-streaming-ai-spam-ua.html'}
def path(slug,l):
    if slug=='suno-ai-streaming-spam' and l=='uk': return SPECIAL[('suno-streaming-ai-spam','uk')]
    return {'uk':f'{slug}-ua.html','en':f'{slug}.html'}.get(l,f'{l}/{slug}.html')
SVCURL={'mixing':'mixing','mastering':'mastering','arrangement':'arrangement','suno':'suno-production','vocal':'vocal-recording'}
def svc_href(svc,l):
    s=SVCURL[svc]; return {'uk':f'/{s}-ua.html','en':f'/{s}.html'}.get(l,f'/{l}/{s}.html')
TG='https://t.me/r_music_records'
CTA={
 'mixing':{'uk':('Потрібне зведення, яке звучить скрізь?','Зводжу вокал під мінус і мультитреки онлайн. Спершу оцінюю матеріал, потім погоджуємо ціну, правки й термін — без сюрпризів.','Про зведення'),
           'en':('Need a mix that translates everywhere?','I mix vocals over beats and full multitracks online. I review your files first, then we agree on price, revisions and deadline — no surprises.','About mixing'),
           'de':('Du brauchst einen Mix, der überall funktioniert?','Ich mische Vocals auf Beats und komplette Multitracks online. Zuerst höre ich dein Material an, dann klären wir Preis, Korrekturen und Termin – ohne Überraschungen.','Zum Mixing'),
           'fr':('Besoin d’un mix qui sonne partout ?','Je mixe des voix sur instrumental et des multipistes complets en ligne. J’écoute d’abord vos fichiers, puis on fixe prix, retouches et délai — sans surprise.','Le mixage'),
           'ru':('Нужно сведение, которое звучит везде?','Свожу вокал под минус и мультитреки онлайн. Сначала оцениваю материал, потом согласуем цену, правки и срок — без сюрпризов.','О сведении')},
 'mastering':{'uk':('Готовий мікс? Зробимо мастеринг під реліз','Гучність під стрімінги, чистий верх, щільний низ і однаковий характер на всіх треках релізу.','Про мастеринг'),
           'en':('Mix finished? Let’s master it for release','Streaming-ready loudness, clean highs, solid lows and a consistent character across the whole release.','About mastering'),
           'de':('Mix fertig? Dann mastern wir für den Release','Streaming-taugliche Lautheit, saubere Höhen, ein fester Bass und ein einheitlicher Charakter über den ganzen Release.','Zum Mastering'),
           'fr':('Mix terminé ? Passons au mastering','Un volume adapté au streaming, des aigus propres, des graves solides et un caractère cohérent sur toute la sortie.','Le mastering'),
           'ru':('Микс готов? Сделаем мастеринг под релиз','Громкость под стриминги, чистый верх, плотный низ и единый характер на всех треках релиза.','О мастеринге')},
 'arrangement':{'uk':('Є мелодія або демо — потрібне аранжування?','Перетворю голос під гітару чи сиру ідею на повноцінний трек у потрібному жанрі: інструменти, структура, звук.','Про аранжування'),
           'en':('Have a melody or demo and need an arrangement?','I turn a voice-and-guitar idea or a rough demo into a full track in your genre: instruments, structure and sound.','About arrangement'),
           'de':('Melodie oder Demo da – und du brauchst ein Arrangement?','Ich mache aus einer Gitarre-und-Gesang-Idee oder einem Demo einen vollständigen Track in deinem Genre: Instrumente, Struktur, Sound.','Zum Arrangement'),
           'fr':('Une mélodie ou une démo, et besoin d’un arrangement ?','Je transforme une idée guitare-voix ou une démo brute en morceau complet dans votre style : instruments, structure, son.','L’arrangement'),
           'ru':('Есть мелодия или демо — нужна аранжировка?','Превращу голос под гитару или сырую идею в полноценный трек в нужном жанре: инструменты, структура, звук.','Об аранжировке')},
 'suno':{'uk':('Трек із Suno звучить «штучно»?','Перебираю аранжування з Suno живими та віртуальними інструментами, чищу артефакти, зводжу й мастерю — щоб трек звучав як студійний.','Доопрацювання Suno'),
           'en':('Does your Suno track sound artificial?','I rebuild Suno arrangements with real and virtual instruments, clean up artifacts, then mix and master so the track sounds like a studio production.','Suno production'),
           'de':('Klingt dein Suno-Track künstlich?','Ich baue Suno-Arrangements mit echten und virtuellen Instrumenten neu auf, entferne Artefakte und mische und mastere – damit der Track nach Studio klingt.','Suno-Produktion'),
           'fr':('Votre morceau Suno sonne artificiel ?','Je reconstruis les arrangements Suno avec de vrais instruments et des instruments virtuels, je nettoie les artefacts, puis je mixe et je masterise pour un son de studio.','Production Suno'),
           'ru':('Трек из Suno звучит «искусственно»?','Пересобираю аранжировку из Suno живыми и виртуальными инструментами, чищу артефакты, свожу и мастерю — чтобы трек звучал как студийный.','Доработка Suno')},
 'vocal':{'uk':('Потрібен чистий вокал для релізу?','Запис вокалу, підготовка доріжок, тюнінг і зведення — щоб голос звучав сучасно й природно.','Про запис вокалу'),
           'en':('Need a clean vocal for your release?','Vocal recording, track prep, tuning and mixing — so your voice sounds modern and natural.','About vocal recording'),
           'de':('Du brauchst saubere Vocals für deinen Release?','Gesangsaufnahme, Spurvorbereitung, Tuning und Mixing – damit deine Stimme modern und natürlich klingt.','Zur Gesangsaufnahme'),
           'fr':('Besoin d’une voix propre pour votre sortie ?','Enregistrement vocal, préparation des pistes, tuning et mixage — pour une voix moderne et naturelle.','L’enregistrement vocal'),
           'ru':('Нужен чистый вокал для релиза?','Запись вокала, подготовка дорожек, тюнинг и сведение — чтобы голос звучал современно и естественно.','О записи вокала')},
}
TGL={'uk':'Написати в Telegram ↗','en':'Message on Telegram ↗','de':'Auf Telegram schreiben ↗','fr':'Écrire sur Telegram ↗','ru':'Написать в Telegram ↗'}
FAQT={'uk':'Часті запитання','en':'Frequently asked questions','de':'Häufige Fragen','fr':'Questions fréquentes','ru':'Частые вопросы'}
TOCT={'uk':'Зміст','en':'Contents','de':'Inhalt','fr':'Sommaire','ru':'Содержание'}
e=lambda s: html.escape(s,quote=True)
def inline(t):
    t=e(t).replace('&#x27;',"'").replace('&quot;','"')
    t=re.sub(r'(?<=\d) (?=\d{3}\b)','\u00a0',t)
    t=re.sub(r'`([^`]+)`',r'<code>\1</code>',t)
    t=re.sub(r'\*\*(.+?)\*\*',r'<strong>\1</strong>',t)
    t=re.sub(r'\[([^\]]+)\]\(([^)]+)\)',r'<a href="\2">\1</a>',t)
    return t
def parse(txt):
    meta={};secs=[];faq=[];cur=None;mode='body';buf=[]
    lines=txt.strip('\n').split('\n')
    i=0
    while i<len(lines):
        ln=lines[i].rstrip();i+=1
        m=re.match(r'^(TITLE|DESC|H1|LEAD|KW|SVC):\s*(.*)$',ln)
        if m and cur is None and mode=='body': meta[m.group(1)]=m.group(2).strip();continue
        if ln.strip()=='FAQ:': mode='faq';continue
        if mode=='faq':
            if ln.startswith('? '): faq.append([ln[2:].strip(),''])
            elif ln.strip() and faq: faq[-1][1]=(faq[-1][1]+' '+ln.strip()).strip()
            continue
        if ln.startswith('## '): cur=[ln[3:].strip(),[]];secs.append(cur);continue
        if cur is None: continue
        cur[1].append(ln)
    out=[]
    for h,ls in secs:
        blocks=[];para=[];lst=None
        def flush():
            nonlocal para
            if para: blocks.append('<p>'+inline(' '.join(para))+'</p>');para=[]
        def flushl():
            nonlocal lst
            if lst: blocks.append(f'<{lst[0]}>'+''.join('<li>'+inline(x)+'</li>' for x in lst[1])+f'</{lst[0]}>');lst=None
        for ln in ls:
            s=ln.strip()
            if not s: flush();flushl();continue
            m=re.match(r'^(-|\d+\.)\s+(.*)$',s)
            if m:
                flush();t='ul' if m.group(1)=='-' else 'ol'
                if lst and lst[0]!=t: flushl()
                if not lst: lst=[t,[]]
                lst[1].append(m.group(2));continue
            if s.startswith('> '): flush();flushl();blocks.append('<blockquote><p>'+inline(s[2:])+'</p></blockquote>');continue
            flushl();para.append(s)
        flush();flushl()
        out.append((h,''.join(blocks)))
    return meta,out,faq
def apply(slug,l,txt):
    f=R+path(slug,l);s=open(f,encoding='utf-8').read()
    meta,secs,faq=parse(txt)
    svc=meta.get('SVC','mixing');title=meta['TITLE'];desc=meta['DESC'];h1=meta['H1'];lead=meta['LEAD'];kw=meta.get('KW','')
    # body
    items=[];parts=[]
    n=0
    for idx,(h,b) in enumerate(secs):
        n+=1;items.append(f'<li><a href="#sec-{n}">{e(h)}</a></li>')
        parts.append(f'<h2 id="sec-{n}">{e(h)}</h2>{b}')
        if idx==1:
            t,p,btn=CTA[svc][l]
            parts.append(f'<aside class="article-cta"><p class="article-cta-title">{e(t)}</p><p>{e(p)}</p><div class="article-cta-actions"><a class="btn" href="{svc_href(svc,l)}">{e(btn)} →</a><a class="btn btn-ghost" href="{TG}" target="_blank" rel="noopener">{TGL[l]}</a></div></aside>')
    if faq:
        n+=1;items.append(f'<li><a href="#sec-{n}">{FAQT[l]}</a></li>')
        parts.append(f'<h2 id="sec-{n}">{FAQT[l]}</h2><div class="faq-list">'+''.join(f'<details><summary>{e(q)}</summary><p>{inline(a)}</p></details>' for q,a in faq)+'</div>')
    toc=f'<nav class="article-toc" aria-label="{TOCT[l]}"><p class="article-toc-title">{TOCT[l]}</p><ol>{"".join(items)}</ol></nav>'
    body=f'<p class="article-lead"><strong>{inline(lead)}</strong></p>'+toc+''.join(parts)
    plain=re.sub(r'<[^>]+>',' ',body.replace('</nav>','</nav>'));wc=len(re.sub(r'<nav.*?</nav>',' ',body,flags=re.S).replace('<',' <').split())
    wc=len(re.sub(r'<[^>]+>',' ',re.sub(r'<nav.*?</nav>|<aside.*?</aside>',' ',body,flags=re.S)).split())
    a=s.find('</figure>',s.find('<figure class="article-cover"'))+9
    b=s.find('<section class="related-articles"',a)
    assert a>9 and b>a,(f,a,b)
    s=s[:a]+body+s[b:]
    # hero
    hs=s.find('<section class="article-hero"');he=s.find('</section>',hs)
    hero=s[hs:he]
    hero=re.sub(r'<h1>.*?</h1>',f'<h1>{e(h1)}</h1>',hero,count=1,flags=re.S)
    if 'class="hero-lead"' in hero: hero=re.sub(r'<p class="hero-lead">.*?</p>',f'<p class="hero-lead">{e(desc)}</p>',hero,count=1,flags=re.S)
    else: hero=hero.replace('</h1>',f'</h1><p class="hero-lead">{e(desc)}</p>',1)
    s=s[:hs]+hero+s[he:]
    # head
    s=re.sub(r'<title>.*?</title>',f'<title>{e(title)} | R Music Records</title>',s,count=1,flags=re.S)
    def setmeta(attr,name,val):
        nonlocal s
        pat=re.compile(r'<meta\s+'+attr+r'="'+re.escape(name)+r'"\s+content="[^"]*"\s*/?>')
        if pat.search(s): s=pat.sub(f'<meta {attr}="{name}" content="{e(val)}">',s,count=1)
        elif name in('description','keywords'): s=s.replace('</title>',f'</title><meta {attr}="{name}" content="{e(val)}">',1)
    setmeta('name','description',desc);setmeta('name','keywords',kw)
    setmeta('property','og:title',h1);setmeta('property','og:description',desc)
    setmeta('name','twitter:title',h1);setmeta('name','twitter:description',desc)
    # json-ld
    def fix(m):
        try: d=json.loads(m.group(1))
        except Exception: return m.group(0)
        def upd(o):
            if isinstance(o,dict) and o.get('@type') in ('BlogPosting','Article','TechArticle'):
                o['headline']=h1;o['description']=desc;o['dateModified']=DATE;o['wordCount']=wc
                if kw:o['keywords']=kw
                return True
            if isinstance(o,dict) and o.get('@type')=='FAQPage': return 'drop'
            return False
        if isinstance(d,dict) and '@graph' in d:
            d['@graph']=[x for x in d['@graph'] if upd(x)!='drop']
        else:
            r=upd(d)
            if r=='drop': return ''
        return '<script type="application/ld+json">'+json.dumps(d,ensure_ascii=False)+'</script>'
    s=re.sub(r'<script type="application/ld\+json">\s*(.*?)\s*</script>',fix,s,flags=re.S)
    if faq:
        fq={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":re.sub(r'\*\*|\[|\]\([^)]*\)','',a)}} for q,a in faq]}
        s=s.replace('</head>','<script type="application/ld+json">'+json.dumps(fq,ensure_ascii=False)+'</script>\n</head>',1)
    open(f,'w',encoding='utf-8').write(s)
    return f,wc
if __name__=='__main__':
    for slug in sys.argv[1:]:
        spec=importlib.util.spec_from_file_location('c',os.path.join(os.path.dirname(os.path.abspath(__file__)),f'{slug}.py'));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
        for l in LANGS:
            if l in m.L: print(apply(slug,l,m.L[l]))
