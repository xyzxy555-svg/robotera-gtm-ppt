"""Editable drawing primitives for the existing brand renderer. No slide patterns."""
from pathlib import Path
import json, math, re
from lxml import etree as ET
from PIL import Image

ASSETS=Path(__file__).resolve().parents[1]/"assets"
SYMBOLS=json.loads((ASSETS/"symbols.json").read_text("utf8"))
NS={"a":"http://schemas.openxmlformats.org/drawingml/2006/main",
    "p":"http://schemas.openxmlformats.org/presentationml/2006/main"}
PT=12700
def tag(name):
    pre,part=name.split(':')
    return '{'+NS[pre]+'}'+part

def sub(node,key,**props):
    return ET.SubElement(node,tag(key),{k:str(v) for k,v in props.items()})

def check(ok,msg):
    if not ok:raise ValueError(msg)

def color(c):
    c=c.lstrip('#').upper()
    check(re.fullmatch('[A-F0-9]{6}',c),'颜色需要六位十六进制值')
    return c

def rgb(parent,value):
    value=[value,1] if isinstance(value,str) else value
    c,opacity=value
    check(0<=opacity<=1,'不透明度范围为 0–1')
    n=sub(parent,'a:srgbClr',val=color(c))
    if opacity!=1:sub(n,'a:alpha',val=round(100000*opacity))

def paint(parent,spec):
    if not spec:sub(parent,'a:noFill')
    elif isinstance(spec,dict):
        gradient=sub(parent,'a:gradFill',rotWithShape='1')
        stops=sub(gradient,'a:gsLst')
        prev=-1
        check(len(spec['stops'])>=2,'渐变至少两个色标')
        for pos,c,*a in spec["stops"]:
            check(0<=pos<=1 and pos>=prev,'检查渐变色标的位置和顺序')
            rgb(sub(stops,'a:gs',pos=round(pos*100000)),[c,*a] if a else c)
            prev=pos
        if spec.get("radial"):
            x,y=spec.get("center",[.5,.5])
            check(0<=x<=1 and 0<=y<=1,'渐变中心位置超界')
            sub(sub(gradient,'a:path',path='circle'),'a:fillToRect',
                l=round(x*100000),t=round(y*100000),r=round((1-x)*100000),b=round((1-y)*100000))
            sub(gradient,'a:tileRect')
        else:sub(gradient,'a:lin',ang=round((spec.get('angle',0)%360)*60000),scaled=0)
    else:rgb(sub(parent,'a:solidFill'),spec)

def custom(props,commands,size):
    # Commands use a local coordinate system; PowerPoint keeps editable Bezier nodes.
    geom=sub(props,'a:custGeom')
    for k in ('avLst','gdLst','ahLst','cxnLst'):sub(geom,'a:'+k)
    sub(geom,'a:rect',l='l',t='t',r='r',b='b')
    path=sub(sub(geom,'a:pathLst'),'a:path',w=size[0],h=size[1])
    kinds={'M':('moveTo',2),'L':('lnTo',2),'C':('cubicBezTo',6),'Q':('quadBezTo',4),'Z':('close',0)}
    check(commands and commands[0][0]=='M','路径需要以 M 起笔')
    for op,*args in commands:
        check(op in kinds and kinds[op][1]==len(args),'路径命令或坐标数目错误')
        n=sub(path,'a:'+kinds[op][0])
        for i in range(0,len(args),2):
            sub(n,'a:pt',x=round(args[i]),y=round(args[i+1]))

def vector(slide,obj,box,name):
    x,y,w,h=box
    tree=slide.shapes._spTree
    shape=ET.Element(tag('p:sp'))
    nv=sub(shape,'p:nvSpPr')
    info=sub(nv,'p:cNvPr',id=slide.shapes._next_shape_id,name=name)
    sub(nv,'p:cNvSpPr')
    sub(nv,'p:nvPr')
    props=sub(shape,'p:spPr')
    xf=sub(props,'a:xfrm')
    sub(xf,'a:off',x=round(x*PT),y=round(y*PT))
    sub(xf,'a:ext',cx=round(w*PT),cy=round(h*PT))
    stroke=obj.get('stroke')
    fill=obj.get('fill')
    if 'icon' in obj:
        check(abs(w-h)<.01,'请给图标正方形框')
        check(obj['icon'] in SYMBOLS,'未收录图标 '+obj['icon']+'，也可以自带透明图或可编辑路径')
        label,commands=SYMBOLS[obj['icon']]
        custom(props,commands,(2400,2400))
        info.set('descr','Lucide '+obj["icon"]+' / '+label+' / https://lucide.dev/license')
        stroke=stroke or '97B3FF'
    elif 'path' in obj:
        custom(props,obj['path'],obj.get('view',[1000,1000]))
    elif 'line' in obj:
        pts=obj['line']
        custom(props,[[('L' if i else 'M'),(px-x)*100,(py-y)*100] for i,(px,py) in enumerate(pts)],
               (max(1,round(w*100)),max(1,round(h*100))))
        stroke=stroke or '88B3FF'
    else:
        preset=obj.get('shape','rect')
        check(re.fullmatch('[a-zA-Z0-9]+',preset),'检查 Office 形状名称')
        sub(sub(props,'a:prstGeom',prst=preset),'a:avLst')
    paint(props,fill)
    ln=sub(props,'a:ln',w=round(obj.get('weight',w*.066 if 'icon' in obj else 1)*PT),cap='rnd')
    paint(ln,stroke)
    if obj.get('dash'):sub(ln,'a:prstDash',val='dash')
    sub(ln,'a:round')
    if obj.get('arrow'):sub(ln,'a:tailEnd',type='triangle',w='med',len='med')
    if obj.get('glow'):
        radius,c,alpha=obj['glow']
        rgb(sub(sub(props,'a:effectLst'),'a:glow',rad=round(radius*PT)),[c,alpha])
    tree.insert_element_before(shape,'p:extLst')

def bounds(obj):
    if 'path' in obj:
        view=obj.get('view',[1000,1000])
        check(len(view)==2 and all(type(n) is int and n>0 for n in view),'view 需要两个正整数')
        cmds=obj['path']
        check(cmds and cmds[0] and cmds[0][0]=='M','路径需要以 M 起笔')
        for op,*coords in cmds:
            check({'M':2,'L':2,'C':6,'Q':4,'Z':0}.get(op)==len(coords),'路径命令或坐标数目错误')
            check(all(math.isfinite(v) and 0<=v<=view[i%2] for i,v in enumerate(coords)),
                  '路径坐标超出 view 范围，请调整 view 与外框')
    if 'line' in obj:
        check(len(obj['line'])>=2,'引线缺少端点')
        check(all(len(p)==2 and all(math.isfinite(v) for v in p) for p in obj['line']),'引线坐标无效')
        xx,yy=zip(*obj['line'])
        x,y=min(xx),min(yy)
        box=(x,y,max(.01,max(xx)-x),max(.01,max(yy)-y))
    else:box=obj['box']
    x,y,w,h=box
    check(all(math.isfinite(v) for v in box) and w>0 and h>0 and min(x,y)>=0 and x+w<=960.02 and y+h<=540.02,
          '对象出界 '+str(box))
    check(y>=84 or x+w<=820,'图层进入右上标志保护区')
    return box

def art(slide,o,base,name,box,image_path):
    path=image_path(base,o['image'])
    with Image.open(path) as im:
        iw,ih=im.size
        check(im.getexif().get(274,1)==1,'图片含 EXIF 旋转，请先检查并导出为正向原图')
    x,y,w,h=box
    l,t,r,b=o.get('crop',[0,0,1,1])
    check(0<=l<r<=1 and 0<=t<b<=1,'crop 是原图中从左上到右下的比例坐标')
    ratio=iw*(r-l)/(ih*(b-t))
    ax,ay=o.get('alignImage',[.5,.5])
    check(0<=ax<=1 and 0<=ay<=1,'alignImage 应在 0 到 1 之间')
    if o.get("fit","contain")=="contain":
        ww,hh=min(w,h*ratio),min(h,w/ratio)
        x+=ax*(w-ww)
        y+=ay*(h-hh)
        w,h=ww,hh
    else:
        check(o['fit']=='cover','fit 请用 contain 或 cover')
        if ratio>w/h:
            diff=(r-l)*(1-w/h/ratio)
            l+=diff*ax
            r-=diff*(1-ax)
        else:
            diff=(b-t)*(1-ratio*h/w)
            t+=diff*ay
            b-=diff*(1-ay)
    pic=slide.shapes.add_picture(str(path),*(round(i*PT) for i in (x,y,w,h)))
    pic.name=name
    pic.crop_left,pic.crop_top,pic.crop_right,pic.crop_bottom=l,t,1-r,1-b
    pic._element.xpath('.//p:cNvPr')[0].set('descr',o.get('source',name))

def draw(slide,data,base,text,image_path):
    # A scene is a stack of authored marks and real exhibits. No count-based dispatch.
    for i,o in enumerate(data['layers'],1):
        name=o.get('name') or o.get('icon') or o.get('text','')[:26] or f'图层 {i}'
        try:
            box=bounds(o)
            if 'text' in o:
                from pptx.enum.text import PP_ALIGN
                align={'left':PP_ALIGN.LEFT,'center':PP_ALIGN.CENTER,'right':PP_ALIGN.RIGHT}[o.get('align','left')]
                check(o.get('size',16)>0,'字号须为正数')
                shape=text(slide,name,o['text'],box,o.get('size',16),color(o.get('color','F5F7FA')),
                     o.get('bold',False),align=align,wrap=o.get('wrap',False))
                if shape and 'paint' in o:
                    for props in shape._element.xpath('.//a:rPr'):
                        for old in list(props):
                            if old.tag==tag('a:solidFill'):props.remove(old)
                        paint(props,o['paint'])
                        props.insert(0,props[-1])
            elif 'image' in o:art(slide,o,base,name,box,image_path)
            else:vector(slide,o,box,name)
        except (KeyError,ValueError,TypeError,IndexError,OSError) as exc:
            raise ValueError(f'第 {i} 层 {name} / {exc}') from exc
