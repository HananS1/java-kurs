import json,sys,time,urllib.request,urllib.parse
UA="JobRoulettePreview/0.2 (render test)"
qs=sys.argv[2:];out=sys.argv[1];res={}
def get(params):
    url="https://commons.wikimedia.org/w/api.php?"+urllib.parse.urlencode(params)
    for k in range(8):
        try:
            r=urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':UA}),timeout=30)
            return json.loads(r.read())
        except Exception as e:
            time.sleep(10+k*10)
    return None
for q in qs:
    d=get({'action':'query','list':'search','srsearch':q,'srnamespace':6,'srlimit':40,'format':'json'})
    res[q]=[r['title'] for r in d['query']['search']] if d else 'FAIL'
    json.dump(res,open(out,'w'),ensure_ascii=False,indent=1);time.sleep(4)
print('done')
