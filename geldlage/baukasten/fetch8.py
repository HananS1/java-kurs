import math,json,os,sys,concurrent.futures as cf,urllib.request
from PIL import Image
def tx(lon,z):return int((lon+180)/360*2**z)
def ty(lat,z):r=math.radians(lat);return int((1-math.log(math.tan(r)+1/math.cos(r))/math.pi)/2*2**z)
R={'8d':(1,59,20,43),'8k':(117,45,138,28),'8u':(-112,39,-83,20)}
mos=json.load(open('clip/mos.json'));z=8
def get(x,y):
    f=f'tiles/{z}_{y}_{x}.jpg'
    if not os.path.exists(f):
        urllib.request.urlretrieve(f'https://tiles.maps.eox.at/wmts/1.0.0/s2cloudless-2021_3857/default/g/{z}/{y}/{x}.jpg',f)
    return f
for k,(lo0,la0,lo1,la1) in R.items():
    x0,x1,y0,y1=tx(lo0,z),tx(lo1,z),ty(la0,z),ty(la1,z)
    jobs=[(x,y) for x in range(x0,x1+1) for y in range(y0,y1+1)]
    with cf.ThreadPoolExecutor(16) as ex: fs=list(ex.map(lambda a:get(*a),jobs))
    im=Image.new('RGB',((x1-x0+1)*256,(y1-y0+1)*256))
    for (x,y),f in zip(jobs,fs): im.paste(Image.open(f),((x-x0)*256,(y-y0)*256))
    im.save(f'clip/mos{k}.jpg',quality=93);mos[k]={'z':z,'x0':x0,'y0':y0,'w':im.width,'h':im.height}
    print(k,im.size,len(jobs))
json.dump(mos,open('clip/mos.json','w'))
