"""RobotEra body exhibits for the second-stage layout decisions."""
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.util import Pt
from pptx.oxml.xmlchemy import OxmlElement

WHITE, SOFT, ICE, BLUE, RULE = 'F5F7FA','C1CADE','97B9FF','3F66F6','40506B'
CTR, RIGHT = PP_ALIGN.CENTER, PP_ALIGN.RIGHT

def draw(slide,d,base,text,photo,image_path):
    pts=d['points']
    n=len(pts)
    spec=d['logic']
    layout=d['layout']
    focus=d.get('focus','')
    detail=d.get('detail','')
    image=d.get('image')
    def label(name,word,x,y,w,h,sz=17,col=WHITE,bold=False,align=None,lines=False,small=None,center=False):
        shape=text(slide,name,word,(x,y,w,h),sz,col,bold,align,lines,small)
        if center and shape is not None:shape.text_frame.vertical_anchor=MSO_ANCHOR.MIDDLE
        return shape
    def segment(x,y,u,v,c=RULE,weight=1,tip=False):
        ln=slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT,Pt(x),Pt(y),Pt(u),Pt(v))
        ln.name='关系线'
        ln.line.color.rgb=RGBColor.from_string(c)
        ln.line.width=Pt(weight)
        if tip:
            end=OxmlElement('a:tailEnd')
            end.set('type','triangle')
            end.set('w','med')
            end.set('len','med')
            ln.line._get_or_add_ln().append(end)
    def fill(name,x,y,w,h,a,b=None,angle=0,form=MSO_SHAPE.RECTANGLE):
        shape=slide.shapes.add_shape(form,Pt(x),Pt(y),Pt(w),Pt(h))
        shape.name=name
        shape.line.fill.background()
        if b:
            shape.fill.gradient()
            shape.fill.gradient_angle=angle
            for stop,color in zip(shape.fill.gradient_stops,[a,b]):stop.color.rgb=RGBColor.from_string(color)
        else:
            shape.fill.solid()
            shape.fill.fore_color.rgb=RGBColor.from_string(a)
        return shape
    def dot(x,y,r=4):
        fill('连接点',x-r,y-r,2*r,2*r,ICE,BLUE,270,MSO_SHAPE.OVAL)
    def block(t,x,y,w,h,align=None,sz=20,body=16):
        label('Panel heading',t['title'],x,y,w,34,sz,WHITE,True,align,small=16)
        label('依据',t['body'],x,y+38,w,h-38,body,SOFT,False,align,True)
    def key_message(x,y,w,anchor,desc):
        rows=len(anchor.splitlines())
        height=rows*39
        first=y-height/2-(37 if desc else 0)
        label('中心判断',anchor,x,first,w,height,29,WHITE,True,small=22)
        if desc: label('解释',desc,x,first+height+13,w,90,17,'CCDCFF',lines=True)
    label('Title',d['title'],47,32,774,55,31,small=26)
    if d.get('subtitle'):
        label('Subtitle',d['subtitle'],48,92,852,43,16,SOFT,lines=True)
    top=147 if d.get('subtitle') else 122
    bottom=477
    mid=(top+bottom)/2
    height=bottom-top
    if layout in ('converge','branch'):
        toward=layout=='converge'
        rail=548 if toward else 361
        x=50 if toward else 427
        w=444 if toward else 479
        span=height/n
        outer=rail+(-32 if toward else 38)
        dest=rail+(63 if toward else -45)
        segment(rail,top+span/2,rail,bottom-span/2,'537EEE',1.8)
        if toward:
            fill('结果区',625,mid-113,286,226,'153988','0B1534',330)
            fill('结果焦点',625,mid-113,286,3,'89C7FF',BLUE)
            segment(rail,mid,dest,mid,'81B7FF',2.4,True)
            key_message(646,mid,248,focus,detail)
        else:
            fill('主题标线',48,mid-96,63,4,BLUE,'8AD3FF')
            segment(dest,mid,rail,mid,ICE,1.8)
            key_message(48,mid,259,focus,detail)
        dot(rail,mid,4)
        for i,t in enumerate(pts):
            y=top+(i+.5)*span
            segment(outer,y,rail,y,'537EEE',1.6)
            dot(outer,y)
            title_y=y-(43 if len(t['body'])>25 and n<4 else 32)
            label('Panel heading',t['title'],x,title_y,w,31,20,WHITE,True,small=17)
            label('依据',t['body'],x,title_y+35,w,span-37,17 if n<=3 else 16,SOFT,lines=True)
    elif layout=='hub':
        center=480
        for r,c in [(138,'263A69'),(120,'3962AD')]:
            ring=fill('范围',center-r,mid-r,2*r,2*r,c,form=MSO_SHAPE.OVAL)
            ring.fill.background()
            ring.line.color.rgb=RGBColor.from_string(c)
            ring.line.width=Pt(.85)
        if image:
            photo(slide,'主体原图',image_path(base,image),(360,top-10,240,height+20))
        else:
            fill('整体',387,mid-93,186,186,'2D59D3','071330',300,MSO_SHAPE.OVAL)
            label('中心主题',focus,397,mid-52,166,104,24,WHITE,True,CTR,small=20,center=True)
        for i,t in enumerate(pts):
            isleft=i<(n+1)//2
            count=(n+1)//2 if isleft else n//2
            j=i if isleft else i-(n+1)//2
            y=mid if count==1 else mid+(-88 if j==0 else 88)
            anchor=342 if count==1 else 374
            u,v,tx=(305,anchor,45) if isleft else (655,960-anchor,670)
            segment(u,y,v,y,'658BDB',1.25)
            dot(v,y)
            block(t,tx,y-44,245,125,RIGHT if isleft else None,19)
    elif layout=='horizontal':
        pitch=864/n
        for i,t in enumerate(pts):
            x=47+pitch*i
            bar=fill('工序',x,mid-33,pitch-3,66,'102D6A' if i<n-1 else '244AC8','2A57C1' if i<n-1 else '517CFF',0,MSO_SHAPE.CHEVRON)
            bar.adjustments[0]=.19
            label('Panel heading',t['title'],x+16,mid-29,pitch-30,58,20,WHITE,True,CTR,small=15,center=True)
            u=x+pitch/2
            up=i%2==0
            y=mid-66 if up else mid+66
            segment(u,mid+(-33 if up else 33),u,y,'577DE0',1.35)
            dot(u,y,3)
            label('交付说明',t['body'],x+6,y-89 if up else y+11,pitch-12,78,16,SOFT,False,CTR,True,center=True)
    elif layout=='vertical':
        pitch=height/n
        segment(78,top+pitch*.5,78,bottom-pitch*.5,'4875D5',2)
        for i,t in enumerate(pts):
            y=top+pitch*(i+.5)
            fill('顺序节点',57,y-21,42,42,'244EC2','0B1735',270,MSO_SHAPE.OVAL)
            label('顺序',f'{i+1:02}',57,y-20,42,40,15,WHITE,True,CTR,center=True)
            label('Panel heading',t['title'],123,y-26,260,52,20,WHITE,True,small=16,center=True)
            label('交付说明',t['body'],405,y-pitch/2+3,496,pitch-6,16,SOFT,lines=True,center=True)
    elif layout=='rise':
        pitch=864/n
        for i,t in enumerate(pts):
            x=47+i*pitch
            y=bottom-50-(height-205)*i/(n-1)
            fill('递进层级',x,y,pitch-2,bottom-y,'14306E' if i<n-1 else '416AF5','071126',270)
            fill('层级边缘',x,y,pitch-2,2,BLUE,'93C8FF')
            label('层级',str(i+1).zfill(2),x+13,y+6,pitch-22,40,25,'BDCFFF',True)
            label('Panel heading',t['title'],x+3,y-111,pitch-12,35,20,WHITE,True,small=16)
            label('新增能力',t['body'],x+3,y-73,pitch-16,69,16,SOFT,lines=True)
    elif layout=='chain':
        pitch=860/n
        y=mid-12
        for i,t in enumerate(pts):
            x=50+pitch*i
            if i<n-1:segment(x+15,y,x+pitch-12,y,'689AF9',2.5,True)
            dot(x+2,y,7)
            label('Panel heading',t['title'],x-3,y-78,pitch-19,62,21,ICE if i<n-1 else WHITE,True,lines=True,center=True)
            label('机制',t['body'],x-3,y+26,pitch-22,125,17,SOFT,lines=True)
    elif layout in ('sides','bands'):
        groups=spec.get('groups')
        if groups and layout=='sides':
            for j,g in enumerate(groups):
                x=48+450*j
                fill('组别',x,top,413,53,'1F4091','0B1428')
                label('Panel heading',g['label'],x+17,top+5,389,43,21,WHITE,True,small=16,center=True)
                for k,ind in enumerate(g['indices']):
                    block(pts[ind-1],x+13,top+78+k*132,393,119,sz=19)
        elif groups:
            for j,g in enumerate(groups):
                y=top+height/2*j
                fill('组别',48,y+7,169,height/2-23,'0D1836','2247A0',0)
                label('Panel heading',g['label'],58,y+9,149,height/2-27,20,WHITE,True,CTR,True,center=True)
                for k,ind in enumerate(g['indices']):
                    block(pts[ind-1],244+344*k,y+22,318,123,sz=19)
        else:
            mass=[len(p['body'])+len(p['title'])+1 for p in pts]
            cut=48+864*min(.57,max(.43,mass[0]/sum(mass)))
            segment(cut,top+16,cut,bottom-15,RULE,1)
            for i,t in enumerate(pts):
                x,w=(49,cut-80) if not i else (cut+35,875-cut)
                if t.get('image'):photo(slide,'方案图',image_path(base,t['image']),(x,top,w,151))
                y=top+165 if t.get('image') else top+65
                fill('方案标识',x,y-15,54,3,ICE,BLUE)
                block(t,x,y,w,bottom-y,sz=23,body=17)
    elif layout in ('matrix','atlas'):
        axes=spec.get('axes')
        left=194 if axes else 49
        y0=top+44 if axes else top
        pitch=(912-left)/2
        step=(bottom-y0)/2
        if axes:
            for i in range(2):
                label('横轴',axes['columns'][i],left+i*pitch+5,top-4,pitch-10,37,17,ICE,True,CTR,small=14)
                label('纵轴',axes['rows'][i],46,y0+step*i,129,step,17,ICE,True,RIGHT,True,center=True)
        segment(left+pitch,y0,left+pitch,bottom,RULE)
        segment(left,y0+step,912,y0+step,RULE)
        for i,num in enumerate(spec.get('cells',[1,2,3,4])):
            x,y=left+(i%2)*pitch,y0+(i//2)*step
            if spec.get('highlight')==num:
                fill('重点区域',x+1,y+1,pitch-2,step-2,'1C419F','08112C',325)
            if axes:
                block(pts[num-1],x+20,y+19,pitch-38,step-20,sz=19)
            else:
                fill('定位线',x+18,y+30,3,67,BLUE,'1E2C4D',270)
                block(pts[num-1],x+39,y+23,pitch-57,step-24)
    elif layout=='spotlight':
        first=spec['primary']-1
        hero=pts[first]
        others=pts[:first]+pts[first+1:]
        fill('主张底色',47,top+6,374,height-12,'173FA0','060C1E',315)
        label('Panel heading',hero['title'],72,mid-109,326,98,26,WHITE,True,lines=True,center=True)
        label('主张说明',hero['body'],72,mid+3,318,124,17,'DAE7FF',lines=True)
        gap=height/len(others)
        for j,t in enumerate(others):
            y=top+gap*(j+.5)
            segment(421,y,460,y,'7299F6',1.5)
            dot(460,y)
            block(t,482,y-43,422,gap-9)
    else:raise ValueError('未知构图 '+layout)
    if d.get('note'):
        label('来源',d['note'],48,496,862,30,11,SOFT,lines=True)
