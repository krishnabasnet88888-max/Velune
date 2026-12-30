import json, pathlib
# Run after editing locales/*.json or this file: python3 build.py
L={p.stem:json.loads(p.read_text('utf8')) for p in sorted(pathlib.Path('locales').glob('*.json'),reverse=True)}
pathlib.Path('js/locales.js').write_text('window.LOCALES='+json.dumps(L,ensure_ascii=False),'utf8')
def t(k,tag='span',a=''): return f'<{tag} data-i18n="{k}"{a}></{tag}>'
def img(i,alt,w,h,a='loading="lazy"'): return f'<img src="https://images.unsplash.com/photo-{i}?auto=format&fit=crop&w={w}&q=75" width="{w}" height="{h}" data-i18n-alt="{alt}" alt="" {a}>'
BOOK,OPEN,LIB='1512820790803-83ca734da794','1495446815901-a7297e633e8d','1481627834876-b7833e8f5570'
heat='<span class="heat" role="img" data-i18n-aria-label="heat">'+'<i class="on"></i>'*3+'<i></i>'*2+'</span>'
select='<select class="lang" data-i18n-aria-label="language"></select>'
links=''.join(f'<li><a href="{h}" data-i18n="{k}"></a></li>' for h,k in [('index.html','home'),('index.html#cats','cats'),('index.html#latest','latest'),('index.html#letter','letter')])
def page(name,body):
    url=f'https://example.com/{name}'
    alts=''.join(f'<link rel="alternate" hreflang="{l}" href="{url}?lang={l}">' for l in L)
    pathlib.Path(name).write_text(f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title data-i18n="title">Velune</title>
<meta name="description" data-i18n-content="desc">
<meta property="og:title" data-i18n-content="title"><meta property="og:description" data-i18n-content="desc">
<meta property="og:image" content="https://images.unsplash.com/photo-{OPEN}?w=1200"><meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="{url}">{alts}<link rel="alternate" hreflang="x-default" href="{url}">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 8 8'%3E%3Ccircle cx='4' cy='4' r='4' fill='%23E0798C'/%3E%3C/svg%3E">
<link rel="stylesheet" href="css/tokens.css"><link rel="stylesheet" href="css/base.css"><link rel="stylesheet" href="css/components.css"><link rel="stylesheet" href="css/pages.css">
</head>
<body>
<a class="skip" href="#main" data-i18n="skip"></a>
<header class="top"><div class="wrap bar"><a class="brand" href="index.html">Velune</a>
<nav id="nav" data-i18n-aria-label="menu"><ul>{links}</ul></nav>
<div class="tools">{select}<button class="theme" data-i18n-aria-label="theme">◐</button><button class="menu" aria-controls="nav" aria-expanded="false" data-i18n-aria-label="menu">☰</button></div></div></header>
<main id="main">{body}</main>
<footer><div class="wrap">{t('adult','p')}{select}<p>Velune</p></div></footer>
<p id="live" class="skip" aria-live="polite"></p>
<script src="js/locales.js"></script><script src="js/i18n.js"></script><script src="js/main.js"></script>
</body>
</html>
''','utf8')
cards=''.join(f'<article class="card fade">{img(i,al,640,480)}<h3><a href="story.html" data-i18n="s{n}"></a></h3>{t(f"d{n}","p")}</article>' for n,i,al in [(1,BOOK,'bookAlt'),(2,LIB,'libAlt'),(3,OPEN,'heroAlt')])
rail=''.join(f'<a href="#latest" data-i18n="{k}"></a>' for k in ['romance','erotica','slow','flash','serial'])
page('index.html',f'''<div class="wrap">
<div class="hero"><div>{t('hero','h1')}{t('sub','p')}<a class="btn" href="story.html" data-i18n="start"></a></div>{img(OPEN,'heroAlt',800,1000,'fetchpriority="high"')}</div>
<section class="feature fade">{img(LIB,'libAlt',900,600)}<div>{t('slow','span',' class="tag"')}{heat}{t('featured','h2')}{t('teaser','p')}{t('quote','blockquote')}<a href="story.html" data-i18n="start"></a></div></section>
<section id="cats">{t('cats','h2')}<div class="rail">{rail}</div></section>
<section id="latest" class="latest">{t('latest','h2')}<div class="grid">{cards}</div></section>
<section id="letter" class="news">{t('news','h2')}<form><input type="email" required autocomplete="email" data-i18n-placeholder="email" data-i18n-aria-label="email"><button class="btn" data-i18n="join"></button></form><p id="sent" role="status" data-i18n="sent" hidden></p></section>
</div>''')
page('story.html',f'''<article class="reader">{t('slow','span',' class="tag"')}{heat}{t('featured','h1')}{t('meta','p')}{img(LIB,'libAlt',900,600,'')}{t('p1','p')}{t('p2','p')}{t('quote','blockquote')}{t('p3','p')}{t('p4','p')}<div class="pager"><a href="index.html#latest" data-i18n="prev"></a><a href="index.html#latest" data-i18n="next"></a></div></article>''')
