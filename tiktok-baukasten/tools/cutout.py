from PIL import Image,ImageDraw,ImageFilter,ImageOps,ImageEnhance
import json
D=[ # display coords on grid.png (clockwise from hat crown)
(372,30),(545,26),(552,70),(600,92),(628,112),(615,128),(556,138),(546,178),(550,212),(575,250),(600,280),(625,300),(648,330),(665,360),(673,400),(678,450),
(688,500),(695,560),(700,700),(706,850),(712,1000),(718,1150),(726,1300),(728,1362),(640,1362),(618,1352),(615,1395),(560,1402),(470,1402),
(455,1378),(335,1372),(322,1412),(240,1438),(152,1447),(150,1430),(225,1398),(232,1368),(236,1300),(246,1150),(258,1000),(275,900),(293,850),(300,800),(308,740),(318,690),(326,625),
(300,675),(265,700),(235,725),(205,752),(185,790),(168,822),(150,800),(130,760),(122,720),(70,712),(40,690),(36,668),(68,652),(118,642),(140,632),(165,610),(190,575),(210,545),(228,515),(262,450),(305,370),
(340,300),(372,250),(392,240),(380,222),(330,218),(262,230),(252,222),(300,180),(355,160),(392,140),(395,120),(318,108),(308,95),(345,82),(372,80)]
P=[(x+180,y+40) for x,y in D]
im=Image.open('schnabel.png').convert('RGB')
m=Image.new('L',im.size,0);ImageDraw.Draw(m).polygon(P,fill=255)
m=m.filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.GaussianBlur(1.6))
g=ImageOps.grayscale(im);g=ImageEnhance.Contrast(g).enhance(1.25)
sep=ImageOps.colorize(g,'#140804','#f4e2c2')
out=sep.convert('RGBA');out.putalpha(m)
bb=m.getbbox();out=out.crop(bb);out.save('pest_cut.png');print(bb,out.size)
json.dump({'bbox':bb},open('pest_cut.json','w'))
prev=Image.new('RGB',out.size,(40,12,6));prev.paste(out,(0,0),out);prev.resize((out.width//2,out.height//2)).save('pest_cut_prev.png')
