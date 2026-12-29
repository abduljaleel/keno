"""Convert the Keno single-page build into crawlable static pages. Run with the source HTML as argv[1] from the output directory."""
from feelings import enhance
import json,sys,re,html,datetime,base64
from pathlib import Path
E=html.escape
base='https://keno.gumloft.cc/'
source=Path(sys.argv[1]).read_text()
data=json.JSONDecoder().raw_decode(source.split('const DATA=')[1])[0]
Q,A=data['quotes'],data['animals']; n=len(Q)
topics={'The Unlit Kiln':'Building Trust','Two Lows a Day':'Second Chances','The Stone in Your Hand':'Getting Started','One True String':'Finding Direction','The Quiet Jar':'Perseverance','The June Drop':'Choosing Priorities',
        'The Spare Chair':'Taking the Initiative', 'The Painted Stones':'Recognising Progress',
        'Orange Twine':'Taking Responsibility', 'The Other End':'Starting Again',
        'Lost Here First':'Learning from Mistakes'}
paths=['/stories/'+re.sub('[^a-z0-9]+','-',q['title'].lower()).strip('-')+'/' for q in Q]
assert len(set(paths))==n
Path('images').mkdir(exist_ok=True)
for a in A:
    header,raw=a['img'].split(',',1)
    a['url']='/images/'+a['key']+('.webp' if 'webp' in header else '.svg')
    Path(a['url'][1:]).write_bytes(base64.b64decode(raw))
Path('icon.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 56 56"><rect width="56" height="56" rx="13" fill="#193f37"/><g fill="#fcf9f1" transform="translate(8 10)">'+source.split('aria-hidden="true">')[1].split('</svg>')[0]+'</g></svg>')
head=source.split('<title>')[0]
body='<style>'+source.split('<style>')[1].split('<script>')[0]
body=body.replace('.pager button','.pager a').replace('href="#top"><svg','href="/"><svg').replace('</style>','.pager a{font-weight:bold}.item{font-weight:600}.intro{max-width:60ch;color:var(--minor)}#reading a{text-decoration:underline}a:focus-visible{outline:3px solid var(--accent)}</style>')
js='const $=id=>document.getElementById(id);let timer;\nfunction theme'+source.split('function theme')[1].split('function show')[0]+"$('copy').onclick="+source.split("$('copy').onclick=")[1].split('function start')[0]
js+='function legacy(){const p='+json.dumps(paths)+'[Number(location.hash.slice(2))-1];if(/^#q[0-9]+$/.test(location.hash)&&p)location.replace(p)}legacy();addEventListener("hashchange",legacy);'
for j,path in enumerate(['/']+paths):
    home=j==0;i=(j-1)%n;q=Q[i];a=A[(n-1-i)%len(A)];url=base+path[1:];topic=topics.get(q['title'],'Motivation')
    title='Keno Quotes | Original Motivational Quotes & Short Stories' if home else q['title']+' – A Story About '+topic+' | Keno Quotes'
    desc='Read original motivational quotes and short stories about perseverance, second chances and getting started. Meet a threatened Australian animal with each story.' if home else '“'+html.unescape(q['quote'])+'” Read Keno’s short story about '+topic.lower()+'.'
    schema={'@context':'https://schema.org','@type':'WebSite' if home else 'Article','url':url,'name':'Keno Quotes' if home else q['title'],'description':desc,'inLanguage':'en-AU'}
    if not home:schema.update(headline=q['title'],datePublished=datetime.datetime.strptime(q['date'],'%A, %d %B %Y').date().isoformat(),mainEntityOfPage=url,author={'@type':'Organization','name':'Keno Quotes','url':base})
    meta=f'''<title>{E(title)}</title>
<meta name="description" content="{E(desc)}"><link rel="canonical" href="{url}"><link rel="icon" href="/icon.svg" type="image/svg+xml">
<meta property="og:site_name" content="Keno Quotes"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{url}"><meta property="og:type" content="{'website' if home else 'article'}">
<script type="application/ld+json">{json.dumps(schema,ensure_ascii=False).replace('<',chr(92)+'u003c')}</script>'''
    b=body.replace('<img id="pic" alt="">',f'''<img id="pic" src="{a['url']}" class="{a['key']}" alt="{E(a['name'])} illustration" fetchpriority="high">''').replace('id="source"','id="source" href="'+E(a['src'])+'"')
    for key,k in [('prev',i-1),('next',(i+1)%n)]:b=b.replace('<button id="'+key+'">','<a href="'+paths[k]+'" id="'+key+'">',1).replace('</button><b id="count"','</a><b id="count"').replace('</span></button></div>\n<article','</span></a></div>\n<article')
    archive=''.join(f'''<a class="item" href="{paths[k]}" aria-current="{'page' if not home and k==i else 'false'}"><span class="tag">{k+1:02}</span><strong>{E(Q[k]['title'])}</strong><i>{E(Q[k]['date'].split(', ')[-1])}</i>↗</a>''' for k in reversed(range(n)))
    b=b.replace('[aria-current=true]','[aria-current=page]')
    if home:
        b=b.replace('href="#reading"','href="'+paths[i]+'#reading"').replace('story　↓','story　→')
        b=b.split('<article')[0]+'<section id="archive"><div class="tag">Keno Quotes</div><h1>Motivational quotes and short stories</h1><p class="intro">From a piano tuner’s first lesson to an orchard keeper’s hardest choice, each story explores one original quote. Read about starting small, staying patient and knowing when to let go. Each entry also introduces a threatened Australian animal.</p><div id="list"></div></section></main>'+b.split('</main>')[1]
    else:b=b.replace('Behind the quote','Behind the quote · '+E(topic))
    for key,val in {'quote':'“'+q['quote']+'”','animal':E(a['name']),'sci':E(a['sci']),'fact':E(a['fact']),'count':f'{i+1:02} / {n:02}','title':E(q['title']),'date':E(q['date'])+' · '+str((len(' '.join(q['story']).split())+224)//225)+' min read','story':''.join('<p>'+p+'</p>' for p in q['story']),'take':q['takeaway'],'list':archive}.items():b=b.replace('id="'+key+'">','id="'+key+'">'+val)
    out=Path(path[1:])/'index.html';out.parent.mkdir(parents=True,exist_ok=True);out.write_text(enhance(head+meta+b+'<script>'+js+'</script></body></html>',a['key'],home))
Path('robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: '+base+'sitemap.xml\n')
Path('sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join('<url><loc>'+base+p[1:]+'</loc></url>\n' for p in ['/']+paths)+'</urlset>')
