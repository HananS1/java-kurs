import json,sys,time,urllib.request,urllib.parse
UA="JobRoulettePreview/0.2 (render test)"
titles=sys.argv[2:]
p={'action':'query','titles':'|'.join(titles),'prop':'imageinfo','iiprop':'url|size|extmetadata','iiurlwidth':int(__import__('os').environ.get('TW','700')),'format':'json'}
url="https://commons.wikimedia.org/w/api.php?"+urllib.parse.urlencode(p)
for k in range(8):
    try:
        d=json.loads(urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':UA}),timeout=30).read());break
    except Exception as e: time.sleep(10+10*k)
out={}
for pg in d['query']['pages'].values():
    ii=pg['imageinfo'][0];out[pg['title']]={'thumb':ii['thumburl'],'lic':ii['extmetadata'].get('LicenseShortName',{}).get('value'),'artist':ii['extmetadata'].get('Artist',{}).get('value','')[:120],'date':ii['extmetadata'].get('DateTimeOriginal',{}).get('value','')[:60]}
json.dump(out,open(sys.argv[1],'w'),ensure_ascii=False,indent=1);print(json.dumps(out,ensure_ascii=False,indent=1))
