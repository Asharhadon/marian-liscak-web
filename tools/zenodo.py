import json, yaml, glob, os, re, subprocess
W='/home/claude/web/src/content/works'; T='/home/claude/web/src/content/translations/en'; OUT='/home/claude/web/exports/zenodo'
SITE='https://marian-liscak-web.vercel.app'
css="""body{font-family:'Alegreya',Georgia,serif;font-size:11.5pt;line-height:1.5;max-width:16cm;margin:auto;color:#1c2826}
h1{font-size:20pt;font-weight:500;margin:0 0 .3em}p.meta{font-family:sans-serif;font-size:9.5pt;color:#56645f;margin-bottom:2em}
blockquote{font-style:italic;color:#33403d}"""
items=[]
for p in sorted(glob.glob(W+'/*.md')):
    raw=open(p).read(); fm=yaml.safe_load(raw.split('---')[1]); body=raw.split('---',2)[2]
    id=os.path.basename(p)[:-3]
    if not fm.get('fullText') and fm.get('subtype')!='dizertačná práca': continue
    en=None
    if os.path.exists(f'{T}/{id}.md'): en=yaml.safe_load(open(f'{T}/{id}.md').read().split('---')[1])['title']
    desc_sk=fm.get('abstract') or re.sub(r'\s+',' ',re.sub(r'[*_#\[\]]','',body)).strip()[:600].rsplit(' ',1)[0]+'…'
    desc=f"<p>{desc_sk}</p>"+(f"<p><em>EN:</em> {en}. English translation: {SITE}/en/works/{id}/</p>" if en else '')
    meta={"metadata":{
      "upload_type":"publication",
      "publication_type":"thesis" if fm.get('subtype')=='dizertačná práca' else "article",
      "title":fm['title'],
      "creators":[{"name":"Liščák, Marián","affiliation":"Kysucké múzeum v Čadci","orcid":"DOPLNIŤ-ORCID"}],
      "description":desc,
      "publication_date":f"{fm['year']}-01-01",
      "language":"slk",
      "keywords":(fm.get('keywords') or [])+['Kysuce','regionálne dejiny'],
      "license":"cc-by-4.0",
      "access_right":"open",
      "related_identifiers":[{"identifier":f"{SITE}/sk/prace/{id}/","relation":"isIdenticalTo","resource_type":"publication-article"}]+
        ([{"identifier":fm['url'],"relation":"isVersionOf","resource_type":"publication-article"}] if fm.get('url') else []),
      "notes":("Pôvodne publikované: "+fm['citation']) if fm.get('citation') else "",
      **({"thesis_university":"Univerzita Mateja Bela v Banskej Bystrici, Filozofická fakulta","thesis_supervisors":[{"name":"Škvarna, Dušan"}]} if fm.get('subtype')=='dizertačná práca' else {}),
    },"_kontrola":{"subor_na_nahratie":f"{id}.pdf" if fm.get('fullText') else "PDF dizertácie (2015_DP_Liščák_Marián.pdf)","prava":"overiť – článok vznikol ako zamestnanec Kysuckého múzea / vyšiel v periodiku; pri pochybnostiach nepublikovať","licencia_alternativa":"cc-by-nc-nd-4.0"}}
    json.dump(meta,open(f'{OUT}/{id}.json','w'),ensure_ascii=False,indent=2)
    if fm.get('fullText'):
        md=f"# {fm['title']}\n\n"+body
        html=subprocess.run(['pandoc','-f','gfm','-t','html','--standalone','--metadata',f"title={fm['title']}",'--css','x.css'],input=md,capture_output=True,text=True).stdout
        html=html.replace('<link rel="stylesheet" href="x.css" />',f'<style>{css}</style>')
        html=re.sub(r'<header id="title-block-header">.*?</header>','',html,flags=re.S)
        html=html.replace('</h1>',f'</h1><p class="meta">Marián Liščák · {fm.get("citation","")} · Licencia CC BY 4.0</p>',1)
        open(f'/tmp/{id}.html','w').write(html)
    items.append(id)
print(items)
