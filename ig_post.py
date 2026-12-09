import os,sys,json,time,urllib.request,urllib.parse
TOK=os.environ['INSTAGRAM_ACCESS_TOKEN'];IG='17841460831175433';V='v21.0'
def call(method,path,params):
    params=dict(params,access_token=TOK);data=urllib.parse.urlencode(params).encode()
    url=f'https://graph.facebook.com/{V}/{path}'
    if method=='GET': req=urllib.request.Request(url+'?'+data.decode())
    else: req=urllib.request.Request(url,data=data,method='POST')
    try:
        with urllib.request.urlopen(req,timeout=60) as r: return json.load(r)
    except urllib.error.HTTPError as e:
        b=e.read().decode(); print('ERR',path,b.replace(TOK,'***')[:500]); sys.exit(1)
def wait(cid):
    for _ in range(30):
        s=call('GET',cid,{'fields':'status_code'}).get('status_code')
        if s=='FINISHED': return
        if s in('ERROR','EXPIRED'): print('status',cid,s); sys.exit(1)
        time.sleep(3)
names=sys.argv[1].split(',');caption=open(sys.argv[2]).read()
base='https://raw.githubusercontent.com/WestDms/sawa/main/images/2026-12-09/'
kids=[]
for n in names:
    r=call('POST',f'{IG}/media',{'image_url':base+n,'is_carousel_item':'true'}); kids.append(r['id']); print('child',n,'ok')
for k in kids: wait(k)
c=call('POST',f'{IG}/media',{'media_type':'CAROUSEL','children':','.join(kids),'caption':caption}); wait(c['id']); print('carousel ready')
p=call('POST',f'{IG}/media_publish',{'creation_id':c['id']}); print('published',p['id'])
print(json.dumps(call('GET',p['id'],{'fields':'permalink,timestamp,media_type'})))
