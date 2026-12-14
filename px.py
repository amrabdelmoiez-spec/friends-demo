import io, os, urllib.request
from PIL import Image, ImageDraw
ids=open('px/ids.txt').read().split()
os.makedirs('px',exist_ok=True)
thumbs=[]
for i,u in enumerate(ids):
    url='https://media.pixverse.ai/pixverse%2Ft2i%2Fori%2F'+u+'.png'
    try:
        b=urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'}),timeout=60).read()
        im=Image.open(io.BytesIO(b)); im.load()
        im=im.convert('RGBA') if im.mode in ('RGBA','LA','P') else im.convert('RGB')
        im.thumbnail((1600,1600))
        im.save(f'px/{i:02d}.webp',quality=90,method=6)
        thumbs.append((i,im.copy())); print(i,u,im.size,im.mode)
    except Exception as e: print('ERR',i,u,e)
cols=8; W=220
rows=(len(thumbs)+cols-1)//cols
sh=Image.new('RGB',(cols*W,rows*(W+20)),(60,60,60)); d=ImageDraw.Draw(sh)
for k,(i,im) in enumerate(thumbs):
    t=im.copy(); t.thumbnail((W,W))
    x=(k%cols)*W; y=(k//cols)*(W+20)
    bg=Image.new('RGB',t.size,(200,200,200))
    if t.mode=='RGBA': bg.paste(t,(0,0),t)
    else: bg.paste(t)
    sh.paste(bg,(x,y)); d.text((x+4,y+W+3),str(i),fill='yellow')
sh.save('px/sheet.jpg',quality=80)
