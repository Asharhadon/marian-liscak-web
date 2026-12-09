import json, re, os, glob, subprocess, yaml, sys
import catalog as C
from abstracts import A
OUT='/home/claude/web/src'
os.makedirs(f'{OUT}/content/works',exist_ok=True); os.makedirs(f'{OUT}/data',exist_ok=True)
srcs={os.path.splitext(os.path.basename(p))[0]:p for p in glob.glob('/mnt/user-data/uploads/**/*.docx',recursive=True)}
URL=re.compile(r'<\s*(https?://[^>\s]+)\s*>')
def clean_cit(s):
    s=re.sub(r'\bIn\. ','In: ',s); s=re.sub(r'\s+',' ',s).strip()
    return s
def parse_bits(raw):
    d={}
    m=re.search(r'ISBN[:\s]*([0-9Xx\-]{10,17})',raw); d['isbn']=m.group(1).rstrip('-') if m else None
    m=re.search(r'ISSN[:\s]*(\d{4}-\d{3}[\dXx])',raw); d['issn']=m.group(1) if m else None
    m=re.search(r's\.\s*(\d+)\s*[–-]\s*(\d+)',raw); d['pages']=f'{m.group(1)}–{m.group(2)}' if m else None
    m=re.search(r'(?:^|[.?!\]]\s)In:?\s+(.+?)(?:,\s*(?:19|20)\d\d|,\s*roč\.|\.\s*[Rr]oč\.|\s*\[online|\.\s*\d\.\s*vyd|\.\s*[A-ZČŠŽÚ][\wáäčďéíľĺňóôŕšťúýž .]+\s:\s|\.\s*Dostupné|\.\s*ISBN|$)',raw)
    d['container']=m.group(1).strip(' .,') if m else None
    c=d['container']
    if c:
        c=re.split(r'\.\s*(?:Odovzdané|Rukopis)|\.\s*(?:19|20)\d\d|\.\s*1-2|\.\s*č\.|\s\d/20\d\d|\.\s*s\.?\s*\d',c)[0].strip(' .,')
        if re.match(r'^Kysuce(\s*[:–]|$)',c): c='Kysuce – nezávislý týždenník Kysučanov'
        c=c.replace('Magazín Bystrické zvesti','Bystrické zvesti')
        d['container']=c
    pass
    if d['container'] and len(d['container'])>110: d['container']=d['container'][:107].rsplit(' ',1)[0]+'…'
    m=URL.search(raw); d['url']=m.group(1) if m else None
    if not d['container'] and d['url'] and 'mojekysuce' in d['url']: d['container']='Mojekysuce.sk'
    return d
def md_from_docx(path, part=None):
    md=subprocess.run(['pandoc',path,'-t','gfm-raw_html','--wrap=none'],capture_output=True,text=True).stdout
    md=re.sub(r'!\[[^\]]*\]\([^)]*\)','',md)
    lines=md.split('\n')
    if part is not None:
        idx=[i for i,l in enumerate(lines) if l.strip().startswith('Autor:')]
        a=idx[part]-2 if part<len(idx) else 0
        b=(idx[part+1]-2) if part+1<len(idx) else len(lines)
        # keep footnote defs at the end for all parts
        notes=[l for l in lines if re.match(r'\[\^\d+\]:',l)]
        body=[l for l in lines[a:b] if not re.match(r'\[\^\d+\]:',l)]
        used=set(re.findall(r'\[\^(\d+)\]',' '.join(body)))
        lines=body+['']+[n for n in notes if re.match(r'\[\^(\d+)\]:',n).group(1) in used]
    # drop title + author header lines
    out=[]; skipping=True
    for l in lines:
        t=l.strip().strip('*').strip()
        if skipping and (not t or t.startswith('Autor') or t=='Kysucké múzeum' or 'Liščák' in t and len(t)<60):
            continue
        if skipping and len(t)<140 and not t.endswith('.') and len(out)==0 and not re.match(r'\[\^',t):
            # first title line
            continue
        skipping=False; out.append(l)
    cut=[i for i,l in enumerate(out) if re.match(r'^\**Obrázky',l.strip())]
    if cut: out=out[:cut[0]]
    out=[l for l in out if not re.match(r'^\**Autor:',l.strip())]
    txt='\n'.join(out).strip()+'\n'
    txt=re.sub(r'\n{3,}','\n\n',txt)
    return txt
works=[]; report=[]
for x in C.W:
    RANK={'AAA':0,'AAB':0,'ABD':1,'AEC':1,'AED':1,'AFD':2,'DAI':2,'FAI':2,'GII':3,'MS':3,'BDF':4,'BDE':4,'BEF':4,'EDI':4,'ONLINE':5}
    eds=[C.RAW[i] for i in x['edn']]
    if x['type'] in ('studia','kapitola','kniha','ina'):
        eds=sorted(eds,key=lambda e:RANK.get(e['cat'],9))
    raws=[clean_cit(e['raw']) for e in eds]
    first=parse_bits(raws[0]) if raws else {}
    if x.get('volume') or (x.get('pages') and not raws) or (x['status']!='published' and not raws):
        au='; '.join(a.split(',')[0].upper()+','+a.split(',',1)[1] if ',' in a else a for a in x.get('authors',['Liščák, Marián']))
        cit=f"{au}: {x['title']}."
        if x.get('container'): cit+=f" In: {x['container']}"
        if x.get('volume'): cit+=f", {x['year']}, roč. {x['volume']}"
        if x.get('number'): cit+=f", č. {x['number']}"
        if x.get('pages'): cit+=f", s. {x['pages']}"
        if x.get('issn'): cit+=f". ISSN {x['issn']}"
        cit+='.'
        if x.get('volume') and raws: raws=[cit]+raws[1:]
        elif not raws: raws=[cit]
    fm={
     'title':x['title'],'titleEn':x.get('titleEn'),'year':x['year'],'yearUncertain':bool(x.get('yearUncertain')),
     'type':x['type'],'subtype':x.get('subtype'),'status':x['status'],
     'authors':x.get('authors',['Liščák, Marián']),'role':x.get('role'),
     'themes':x['themes'],'periods':x['periods'],'places':x['places'],
     'citation':raws[0] if raws else None,
     'editions':[{'citation':r,'url':(URL.search(r).group(1) if URL.search(r) else None),'code':e['cat']} for r,e in zip(raws[1:],eds[1:])],
     'categoryCode':eds[0]['cat'] if eds else None,
     'container':x.get('container') or first.get('container'),
     'volume':x.get('volume'),'number':x.get('number'),'pages':x.get('pages') or first.get('pages'),
     'publisher':x.get('publisher'),'address':x.get('address'),'pagesTotal':x.get('pagesTotal'),
     'isbn':x.get('isbn') or first.get('isbn'),'issn':x.get('issn') or first.get('issn'),
     'url':x.get('url') or first.get('url'),'doi':None,'youtube':x.get('youtube'),
     'featured':bool(x.get('featured')),'note':x.get('note'),'needsCheck':x.get('needsCheck'),
     'lang':x.get('lang','sk'),
     'rights':'author' if x['type'] in ('clanok','video') else 'verify',
     'fullText':False,
    }
    if x['id'] in A:
        a=A[x['id']]; fm.update(abstract=a[0],abstractEn=a[1],keywords=a[2],keywordsEn=a[3])
    body=''
    if x.get('fullText') and x.get('textFile') and x['status']=='published':
        p=srcs.get(x['textFile'])
        if p:
            body=md_from_docx(p,x.get('textPart')); fm['fullText']=True
    fm={k:v for k,v in fm.items() if v not in (None,[],'') or k in ('themes','periods','places','editions')}
    with open(f"{OUT}/content/works/{x['id']}.md",'w') as f:
        f.write('---\n'+yaml.safe_dump(fm,allow_unicode=True,sort_keys=False,width=1000)+'---\n\n'+body)
    if fm.get('needsCheck') or fm.get('yearUncertain') or fm['status']!='published':
        report.append((x['id'],fm['status'],fm.get('needsCheck',''),'rok neistý' if fm.get('yearUncertain') else ''))
json.dump({k:{'sk':v[0],'lat':v[1],'lon':v[2],'group':v[3]} for k,v in C.PLACES.items()},open(f'{OUT}/data/places.json','w'),ensure_ascii=False,indent=1)
json.dump({k:{'sk':v[0],'en':v[1],'hint':v[2]} for k,v in C.THEMES.items()},open(f'{OUT}/data/themes.json','w'),ensure_ascii=False,indent=1)
json.dump({k:{'sk':v[0],'en':v[1],'from':v[2],'to':v[3]} for k,v in C.PERIODS.items()},open(f'{OUT}/data/periods.json','w'),ensure_ascii=False,indent=1)
json.dump({k:{'sk':v[0],'en':v[1]} for k,v in C.TYPES.items()},open(f'{OUT}/data/types.json','w'),ensure_ascii=False,indent=1)
json.dump(report,open('/home/claude/build/report.json','w'),ensure_ascii=False,indent=1)
print(len(C.W),'works;',sum(1 for x in C.W if x.get('fullText')),'fullText flagged')
