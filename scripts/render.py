"""Render a UTF-8 slide plan to editable PowerPoint. Requires python-pptx and Pillow."""
import argparse
import json
from pathlib import Path
import tempfile
import unicodedata
from PIL import Image, ImageOps
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR, MSO_AUTO_SIZE
from pptx.oxml.xmlchemy import OxmlElement
from pptx.util import Pt

if __package__:
    from .standard import ASSETS, resolve_page, image_path
else:
    from standard import ASSETS, resolve_page, image_path
if __package__:
    from .brand import normalize
else:
    from brand import normalize
FONT = "Microsoft YaHei"
WHITE, MUTED, BLUE, LIGHT, PANEL, LINE = "F5F7FA", "BEC7D3", "3F66F6", "97B3FF", "161A22", "343B4B"
STANDARD = {"cover", "agenda", "chapter", "closing"}
CHAPTERS = ["company", "insight", "solution", "case"]


def drawn_width(value):
    return sum(1 if unicodedata.east_asian_width(char) in "WFA" else 0.57 for char in value)


def text(slide, name, value, box, size, color=WHITE, bold=False, align=None, wrap=False, minimum=None):
    if not isinstance(value, str):
        raise ValueError(f"{name} must be a string")
    if not value.strip():
        return
    x, y, w, h = box
    lines = value.splitlines()
    minimum = minimum or size
    while size > minimum and max(map(drawn_width, lines))*size > w*0.98:
        size -= 1
    if not wrap and max(map(drawn_width, lines))*size > w*1.02:
        raise ValueError(f"{name} exceeds its text slot; shorten the wording or split the page")
    if wrap:
        from math import ceil
        count = sum(max(1,ceil(drawn_width(line)*size/(w*0.98))) for line in lines)
        if count*size*1.24 > h+2:
            raise ValueError(f"{name} exceeds its multiline slot; shorten the wording or split the page")
    elif len(lines)*size*1.14 > h+3:
        raise ValueError(f"{name} needs fewer lines")
    shape = slide.shapes.add_textbox(*(Pt(v) for v in box))
    shape.name = name
    tf = shape.text_frame
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.word_wrap = wrap
    tf.auto_size = MSO_AUTO_SIZE.NONE
    tf.vertical_anchor = MSO_ANCHOR.TOP
    for i, line in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        if align is not None:
            p.alignment = align
        p.space_before = p.space_after = 0
        p.line_spacing = 1.0
        run = p.add_run()
        run.text = line
        font = run.font
        font.name, font.size, font.bold = FONT, Pt(size), bold
        font.color.rgb = RGBColor.from_string(color)
        prop = run._r.get_or_add_rPr()
        prop.set("lang", "zh-CN")
        ea = OxmlElement("a:ea")
        ea.set("typeface", FONT)
        prop.append(ea)
    return shape


def rect(slide, name, box, color):
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, *(Pt(v) for v in box))
    shape.name = name
    shape.fill.solid()
    shape.fill.fore_color.rgb = RGBColor.from_string(color)
    if name in ("阶段规模","金额变化"):
        shape.fill.gradient()
        shape.fill.gradient_angle = 90
        stops=shape.fill.gradient_stops
        for stop,shade in zip(stops,({"3F66F6":"1C3587","3156B7":"172E6A","97B3FF":"456DD5","87909E":"434D60"}[color],color)):
            stop.color.rgb=RGBColor.from_string(shade)
    shape.line.fill.background()
    return shape


def picture(slide, name, file, box, crop=False):
    x, y, w, h = box
    if crop:
        # Normalize camera orientation. Keep the original aspect ratio and crop centrally.
        from io import BytesIO
        with Image.open(file) as img:
            img = ImageOps.exif_transpose(img)
            iw, ih = img.size
            stream = BytesIO()
            img.save(stream, format="PNG")
            stream.seek(0)
        shape = slide.shapes.add_picture(stream, Pt(x), Pt(y), Pt(w), Pt(h))
        delta = (iw/ih)/(w/h)
        if delta > 1:
            shape.crop_left = shape.crop_right = (1-1/delta)/2
        else:
            shape.crop_top = shape.crop_bottom = (1-delta)/2
    else:
        shape = slide.shapes.add_picture(str(file), Pt(x), Pt(y), Pt(w), Pt(h))
    shape.name = name
    return shape


def entries(data, key, low, high):
    value = data[key]
    if not isinstance(value, list) or not low <= len(value) <= high:
        raise ValueError(f"{key} requires {low}–{high} entries")
    return value


def background(slide, file):
    return picture(slide, "品牌背景", ASSETS/file, (0, 0, 960, 540))


def header(slide, data):
    text(slide, "页标题", data["title"], (47, 35, 774, 57), 31, minimum=23)
    text(slide, "导语", data.get("subtitle",""), (48, 93, 865, 45), 15, MUTED, wrap=True)


def cover(slide, d, base):
    background(slide, "cover-bg.jpg")
    picture(slide,"星动纪元标志",ASSETS/"white-logo.png",(47.27,44.73,97.82,36.0))
    picture(slide,"物流机器人主视觉",ASSETS/"cover-robot.png",(544,64,368.89,476))
    text(slide,"封面标题",d["title"],(43.5,226,480,142),50,minimum=32)
    text(slide,"日期或版本",d.get("date",""),(43.5,452,455,34),13,WHITE)


def agenda(slide, d, base):
    background(slide,"contents-bg.jpg")
    items=entries(d,"items",2,4)
    xs=({4:[49,281,536,758],3:[68,361,651],2:[115,526]})[len(items)]
    for i,(item,x) in enumerate(zip(items,xs)):
        w=(xs[i+1]-x-18) if i<len(xs)-1 else 949-x
        if d.get("standard") and not d.get("editable_numbers"):
            nx = [43.68,281.79,534.97,758.0][i] if len(items)==4 else x
            picture(slide, f"目录编号 {i+1}", ASSETS/f"number-{i+1}.png", (nx,211.77,44.63,44.63))
        else:
            text(slide,f"目录编号 {i+1}",f"{i+1:02d}",(x,206,w,50),39,BLUE,True)
        text(slide,f"目录标题 {i+1}",item["title"],(x,256,w,62),39,minimum=24)
        points=item.get("points",[])
        if not isinstance(points,list) or len(points)>2:
            raise ValueError("agenda points must be a list of up to two short labels")
        offset = [3,6,19,3][i] if len(items)==4 else 3
        for j, point in enumerate(points):
            text(slide,f"目录子项 {i+1}-{j+1}","•  "+point,(x+offset,325+22*j,w-offset,22),12,WHITE,minimum=11)


def chapter(slide, d, base):
    variant=d["variant"]
    if variant not in CHAPTERS:
        raise ValueError("chapter variant must be company/insight/solution/case")
    background(slide,f"chapter-{variant}.jpg")
    num=str(d["number"]).zfill(2)
    if not num.isdigit() or len(num)!=2 or int(num)==0:
        raise ValueError("chapter number must be 01–99")
    if d.get("standard") and int(num) <= 4 and not d.get("editable_numbers"):
        file = "chapter-number-1.png" if num == "01" else f"number-{int(num)}.png"
        box = (47.33,314.8,60.93,55.55) if num=="01" else (43.28,313,55.55,55.55)
        picture(slide,"章节编号 "+num,ASSETS/file,box)
    else:
        text(slide,"章节编号",num,(44,311,70,71),48,BLUE,True)
    x={"company":142.2,"insight":142.2,"solution":115.2,"case":118.5}[variant]
    text(slide,"章节名称",d["title"],(x,314,492-x,72),39,minimum=25)


def closing(slide, d, base):
    background(slide, "closing-bg.jpg")
    text(slide, "结束语", d.get("title", "THANKS"), (60,191,840,148), 100,
         align=PP_ALIGN.CENTER, minimum=44)
    qr = d.get("qr", "@closing-qr.png")
    if qr:
        picture(slide, "联系二维码", image_path(base,qr), (419,349.055,122,122))
    if "contact" in d:
        text(slide, "联系方式", d["contact"], (60,490,840,38), 14, align=PP_ALIGN.CENTER)
    else:
        text(slide, "官网", "www.robotera.com", (296,490,170,38), 14, align=PP_ALIGN.RIGHT)
        text(slide, "销售邮箱", "Sales@robotera.com", (493.82,490,213,38), 14)


def content(slide,d,base):
    if d.get("layout")!="list":
        raise ValueError("content requires an explicit layout. Choose native with ref and text/photos, a purpose-built page, or layout=list for a requested list.")
    header(slide,d)
    items=entries(d,"items",1,5)
    top=150 if d.get("subtitle") else 112
    row=min(85,(484-top)/len(items))
    for i,item in enumerate(items):
        y=top+i*row
        rect(slide,f"行 {i+1} 分隔",(48,y,858,0.8),LINE)
        text(slide,f"要点 {i+1}",item["title"],(50,y+12,250,row-14),21,WHITE,minimum=15)
        text(slide,f"说明 {i+1}",item["body"],(315,y+13,584,row-15),17,MUTED,wrap=True)
    text(slide,"数据口径",d.get("note",""),(48,496,858,31),12,MUTED,wrap=True)


def figure(slide,d,base):
    header(slide,d)
    picture(slide,"现场主图",image_path(base,d["image"]),(48,149,513,316),crop=True)
    text(slide,"现场图说明",d.get("caption",""),(48,473,515,35),13,MUTED,wrap=True)
    items=entries(d,"items",1,3)
    for i,item in enumerate(items):
        y=153+i*107
        text(slide,f"标注编号 {i+1}",f"{i+1:02d}",(586,y,48,40),23,BLUE,True)
        text(slide,f"标注主题 {i+1}",item["title"],(636,y,275,40),22,minimum=17)
        text(slide,f"标注说明 {i+1}",item["body"],(636,y+39,275,63),15,MUTED,wrap=True)


def cases(slide,d,base):
    items=entries(d,"items",2,4)
    if not all(t.get("image") for t in items):
        raise ValueError("case 仅用于有逐项图片的案例。文字稿请先拆观点并分析关系，用 pages 和 --logic 选版。")
    header(slide,d)
    gap=18
    w=(862-(len(items)-1)*gap)/len(items)
    for i,item in enumerate(items):
        x=48+i*(w+gap)
        if item.get("image"):
            picture(slide,f"证据图片 {i+1}",image_path(base,item["image"]),(x,155,w,145),crop=True)
            y=320
        else:
            y=176
        text(slide,f"结果或动作 {i+1}",item["title"],(x,y,w,68),27,BLUE,True,wrap=True)
        text(slide,f"证据说明 {i+1}",item["body"],(x,y+72,w,95),16,WHITE,wrap=True)
    text(slide,"条件或出处",d.get("note",""),(48,484,862,42),12,MUTED,wrap=True)


def timeline(slide,d,base):
    header(slide,d)
    stages=entries(d,"stages",2,5)
    tasks=entries(d,"tasks",1,5)
    left,right=257,910
    col=(right-left)/len(stages)
    for i,stage in enumerate(stages):
        text(slide,f"里程碑 {i+1}",stage,(left+i*col,152,col-6,52),25,BLUE,True,align=PP_ALIGN.CENTER,minimum=15)
    for i,task in enumerate(tasks):
        start,end=task["start"],task["end"]
        if not isinstance(start,int) or not isinstance(end,int) or not 1<=start<=end<=len(stages):
            raise ValueError("timeline start/end must be 1-based stage indices")
        y=219+i*48
        text(slide,f"任务 {i+1}",task["title"],(48,y,198,38),17,minimum=13)
        rect(slide,f"排期轨道 {i+1}",(left,y+10,right-left,10),PANEL)
        rect(slide,f"任务周期 {i+1}",(left+(start-1)*col+2,y+10,(end-start+1)*col-4,10),BLUE)
    text(slide,"排期说明",d.get("note",""),(48,485,862,37),13,MUTED,wrap=True)


def chart(slide,d,base):
    from pptx.chart.data import CategoryChartData
    from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION
    from math import isfinite
    header(slide,d)
    labels=entries(d,"categories",2,8)
    values=d["values"]
    if len(values)!=len(labels) or any(isinstance(v,bool) or not isinstance(v,(int,float)) or not isfinite(v) for v in values):
        raise ValueError("chart requires one finite numeric value for each category")
    table=CategoryChartData()
    table.categories=labels
    table.add_series(d["series"],values)
    trend=d.get("style")=="trend"
    obj=slide.shapes.add_chart(XL_CHART_TYPE.LINE_MARKERS if trend else XL_CHART_TYPE.COLUMN_CLUSTERED,Pt(62),Pt(159),Pt(830),Pt(300),table)
    obj.name="可编辑数据图表"
    ch=obj.chart
    ch.has_legend=False
    ch.has_title=False
    # python-pptx exposes formatting for series and axes, not the chart canvas.
    # An explicit transparent chart area reveals the gradient from the slide master.
    area = OxmlElement("c:spPr")
    area.append(OxmlElement("a:noFill"))
    outline = OxmlElement("a:ln")
    outline.append(OxmlElement("a:noFill"))
    area.append(outline)
    ch._chartSpace.insert_element_before(area, "c:txPr", "c:externalData", "c:printSettings", "c:extLst")
    ser=ch.series[0]
    ser.format.fill.solid()
    ser.format.fill.fore_color.rgb=RGBColor.from_string(BLUE)
    if trend:
        ser.format.line.color.rgb=RGBColor.from_string(LIGHT)
        ser.format.line.width=Pt(2.75)
        ser.marker.size=7
        ser.marker.format.fill.solid()
        ser.marker.format.fill.fore_color.rgb=RGBColor.from_string(BLUE)
    else:
        ser.format.line.fill.background()
        if "highlight" in d:
            index=labels.index(d["highlight"])
            ser.format.fill.fore_color.rgb=RGBColor.from_string("435576")
            point=ser.points[index]
            point.format.fill.solid()
            point.format.fill.fore_color.rgb=RGBColor.from_string(BLUE)
    ch.value_axis.has_major_gridlines=False
    for axis in [ch.value_axis,ch.category_axis]:
        axis.format.line.color.rgb=RGBColor.from_string(LINE)
        axis.tick_labels.font.name=FONT
        axis.tick_labels.font.size=Pt(13)
        axis.tick_labels.font.color.rgb=RGBColor.from_string(MUTED)
    plot=ch.plots[0]
    plot.has_data_labels=True
    plot.data_labels.position=XL_LABEL_POSITION.ABOVE if trend else XL_LABEL_POSITION.OUTSIDE_END
    plot.data_labels.font.name=FONT
    plot.data_labels.font.size=Pt(14)
    plot.data_labels.font.color.rgb=RGBColor.from_string(WHITE)
    text(slide,"单位",d["unit"],(70,135,700,29),13,MUTED)
    text(slide,"数据口径",d.get("note",""),(48,480,858,45),13,MUTED,wrap=True)


def contained_picture(slide, name, file, box):
    """Fit the whole product inside the specified box, including hands and base."""
    x, y, w, h = box
    with Image.open(file) as img:
        iw, ih = img.size
    scale = min(w / iw, h / ih)
    width, height = iw * scale, ih * scale
    return picture(slide, name, file, (x+(w-width)/2, y+(h-height)/2, width, height))


def product(slide, d, base):
    """Product view like pages 10–12: native cutouts between two columns of callouts."""
    header(slide, d)
    photos = entries(d, "images", 1, 2)
    photo_width = 336 / len(photos)
    for idx, path in enumerate(photos):
        contained_picture(slide, f"产品原图 {idx+1}", image_path(base,path),
                          (312+photo_width*idx, 145, photo_width, 292))
    for side, x, align in [("left", 48, PP_ALIGN.RIGHT), ("right", 668, PP_ALIGN.LEFT)]:
        items = entries(d, side, 1, 3)
        spacing = 300 / len(items)
        for i, item in enumerate(items):
            y = 146 + spacing * (i+0.5) - 44
            text(slide, f"{side} 规格 {i+1}", item["title"], (x, y, 244, 34),
                 20, LIGHT, True, align=align, minimum=16)
            text(slide, f"{side} 说明 {i+1}", item["body"], (x, y+35, 244, 55),
                 15, WHITE, align=align, wrap=True)
    text(slide, "机型与配置", d.get("caption", ""), (170, 454, 620, 36),
         17, WHITE, align=PP_ALIGN.CENTER)
    text(slide, "产品注释", d.get("note", ""), (48, 493, 864, 34), 12, MUTED, wrap=True)


def panorama(slide, d, base):
    """Use the standard overview composition: full scene, stage labels and side notes."""
    header(slide, d)
    file = image_path(base, d.get("image", "@assembly.png"))
    contained_picture(slide, "全景主图", file, (45, 145, 575, 228))
    stages = entries(d, "stages", 2, 6)
    width = 568 / len(stages)
    for i, label in enumerate(stages):
        x = 49 + width*i
        rect(slide, f"环节底色 {i+1}", (x,393,width-4,36), "1947B9" if i%2==0 else "121851")
        text(slide, f"环节 {i+1}", label, (x+2,398,width-8,29), 17,
             WHITE, True, align=PP_ALIGN.CENTER, minimum=13)
    for i, item in enumerate(entries(d,"items",1,3)):
        y = 155 + 100*i
        text(slide, f"区域 {i+1}", item["title"], (650,y,260,35), 21, LIGHT, True, minimum=16)
        text(slide, f"业务 {i+1}", item["body"], (650,y+36,260,60), 15, WHITE, wrap=True)
    text(slide, "方案说明", d.get("note",""), (48,470,860,44), 14, MUTED, wrap=True)


def actions(slide, d, base):
    """Two consecutive real frames per action, arranged as in reference page 32."""
    text(slide, "案例主题", d["title"], (46, 26, 765, 40), 19, minimum=15)
    groups = entries(d, "groups", 2, 3)
    width = 882 / len(groups)
    for col, group in enumerate(groups):
        x = 44 + col*width
        text(slide, f"动作类别 {col+1}", group["title"], (x,69,width-16,38),
             25, BLUE, True, minimum=18)
        text(slide, f"动作原理 {col+1}", group["summary"], (x,109,width-16,39),
             13, WHITE, wrap=True)
        rows = entries(group,"rows",1,3)
        pitch = 340/len(rows)
        for j, row in enumerate(rows):
            y = 151 + j*pitch
            tag = f"动作 {col+1}.{j+1}"
            pair = entries(row,"images",2,2)
            frame_width = (width-28)/2
            for k, path in enumerate(pair):
                contained_picture(slide, f"{tag} 帧 {k+1}", image_path(base,path),
                                  (x+k*(frame_width+10),y,frame_width,pitch-32))
            text(slide, tag+" 说明", row["caption"], (x,y+pitch-29,width-14,28),
                 12, LIGHT, minimum=10)
    text(slide, "动作总结", d.get("note",""), (44,495,870,34), 13, WHITE,
         align=PP_ALIGN.CENTER, minimum=11)


def sequence(slide,d,base):
    header(slide,d)
    for i,frame in enumerate(entries(d,"frames",2,2)):
        x=47+441*i
        contained_picture(slide,"实拍 "+str(i+1),image_path(base,frame["image"]),(x,139,425,239))
        rect(slide,"时间线",(x,386,425,1),LINE)
        rect(slide,"时间点",(x,385,46,3),BLUE)
        text(slide,"帧序",f"0{i+1}",(x,399,47,38),22,LIGHT,True)
        text(slide,"动作",frame["title"],(x+54,399,371,38),22,WHITE,True,minimum=17)
        text(slide,"动作细节",frame["body"],(x+54,440,369,48),15,MUTED,wrap=True)
    text(slide,"实拍来源",d.get("note",""),(47,499,865,27),12,MUTED)


def focus(slide,d,base):
    header(slide,d)
    contained_picture(slide,"主体实拍",image_path(base,d["image"]),(47,144,532,316))
    items=entries(d,"items",2,3)
    for i,item in enumerate(items):
        y=148+i*312/len(items)
        rect(slide,"分隔线",(609,y,298,0.8),LINE)
        text(slide,"序号",f"{i+1:02d}",(609,y+9,39,32),16,LIGHT,True)
        text(slide,"动作",item["title"],(651,y+6,254,37),20,WHITE,True,minimum=16)
        text(slide,"依据",item["body"],(651,y+45,257,53),14,MUTED,wrap=True)
    text(slide,"来源",d.get("note",""),(47,481,862,38),12,MUTED,wrap=True)


def analysis(slide,d,base):
    from math import isfinite
    header(slide,d)
    labels=entries(d,"categories",2,6)
    values=d["values"]
    if len(labels)!=len(values) or not all(type(v) in (int,float) and isfinite(v) for v in values):
        raise ValueError("one finite value per category required")
    unit=d["unit"]
    if d["type"]=="funnel":
        if values[0]<=0 or min(values)<0 or values!=sorted(values,reverse=True):
            raise ValueError("funnel needs decreasing non-negative counts and a positive start")
        pitch=314/len(labels)
        for i,(label,v) in enumerate(zip(labels,values)):
            y=146+i*pitch+pitch/2-12
            text(slide,"阶段",label,(48,y,179,28),17,WHITE,minimum=14)
            width=411*v/values[0]
            if width:
                rect(slide,"阶段规模",(237+(411-width)/2,y+12-pitch*.30,width,pitch*.60),BLUE if not i else "3156B7")
            text(slide,"数量",f"{v:,} {unit}",(666,y,129,28),17,WHITE,True,minimum=12)
            rate="起始" if not i else (f"{v/values[i-1]:.1%}" if values[i-1] else "—")
            text(slide,"上一步转化率",rate,(804,y,103,28),16,LIGHT,align=PP_ALIGN.RIGHT)
        text(slide,"口径","环节转化率",(785,123,122,24),12,MUTED,align=PP_ALIGN.RIGHT)
    else:
        levels=[0]
        for v in values:
            levels.append(levels[-1]+v)
        lo,hi=min(levels),max(levels)
        def pos(v):
            return 403-206*(v-lo)/(hi-lo or 1)
        labels=labels+[d.get("total","期末")]
        pitch=848/len(labels)
        rect(slide,"零轴",(52,pos(0),848,1),LINE)
        for i,label in enumerate(labels):
            x=52+i*pitch
            end=i==len(labels)-1
            a,b=(0,levels[-1]) if end else (levels[i],levels[i+1])
            top=min(pos(a),pos(b))
            rect(slide,"金额变化",(x+.19*pitch,top,.62*pitch,max(1,abs(pos(a)-pos(b)))),
                 BLUE if end or not i else (LIGHT if b>=a else "87909E"))
            if not end:
                rect(slide,"衔接",(x+.81*pitch,pos(b),.38*pitch,1),"647289")
            amount=f"{b-a:+,.6g}" if i and not end else f"{b:,.6g}"
            text(slide,"数值",amount,(x,top-28,pitch,26),15,WHITE,True,align=PP_ALIGN.CENTER,minimum=11)
            text(slide,"项目",label,(x,418,pitch,42),15,MUTED,align=PP_ALIGN.CENTER,minimum=11)
        text(slide,"单位",unit,(52,133,430,26),13,MUTED)
    text(slide,"数据来源",d.get("note",""),(48,478,862,45),13,MUTED,wrap=True)


RENDER = {"sequence":sequence,"focus":focus,"funnel":analysis,"waterfall":analysis,"cover":cover,"agenda":agenda,"chapter":chapter,"content":content,
          "figure":figure,"case":cases,"chart":chart,"timeline":timeline,"closing":closing,
          "product":product,"panorama":panorama,"actions":actions}


if __package__:
    from .native import native
    from . import story, exhibits, canvas, compose
else:
    from native import native
    import story, exhibits, canvas, compose
RENDER["native"]=native
RENDER["canvas"]=lambda slide,d,base:canvas.draw(slide,d,base,text,image_path)
RENDER["reasoned"]=lambda slide,d,base:exhibits.draw(slide,d,base,text,contained_picture,image_path)

def build(plan_file, output, logic_file=None, plan_only=False, *, design_file=None, proofs=None, page_id=None, assemble=None):
    data=json.loads(plan_file.read_text(encoding="utf-8-sig"))
    if output.resolve() in [p.resolve() for p in (logic_file,plan_file) if p] or output.suffix.lower()!='.pptx':
        raise ValueError("请使用独立的 .pptx 输出路径")
    if design_file:
        if logic_file or output.resolve()==design_file.resolve():
            raise ValueError("请单独使用 --design，并指定独立输出路径")
        return compose.run(plan_file,output,design_file,plan_only,proofs,page_id,assemble,
                           lambda slides,path: emit(slides,path,plan_file))
    if proofs or page_id or assemble:
        raise ValueError("试画和合稿请使用 --design")
    if "pages" in data:
        slides,summary=story.prepare(data,logic_file)
        data={"slides":slides}
        output.parent.mkdir(parents=True,exist_ok=True)
        report=output.with_suffix(".plan.md")
        report.write_text(summary,encoding="utf8")
        print(report)
        if plan_only:return
    elif logic_file or plan_only or any(s.get("type") in ("reasoned","canvas") for s in data.get("slides",[])):
        raise ValueError("新主题请使用 brief、pages 和 --design")
    if not isinstance(data.get("slides"),list) or not data["slides"]:
        raise ValueError("slides must contain at least one slide")
    return emit(data["slides"],output,plan_file)


def emit(slides,output,plan_file):
    prs=Presentation(ASSETS/"black-theme.pptx")
    # The two layout names are fixed by the supplied PowerPoint master.
    body_layout = prs.slide_layouts.get_by_name("标题与项目符号")
    blank_layout = prs.slide_layouts.get_by_name("空白")
    if body_layout is None or blank_layout is None:
        raise ValueError("the supplied black presentation master is required")
    seed=prs.slides._sldIdLst[0]
    prs.part.drop_rel(seed.rId)
    prs.slides._sldIdLst.remove(seed)
    for idx,d in enumerate(slides,1):
        try:
            d=resolve_page(d)
            kind=d["type"]
            joint_logo=kind=="native" and int(d["ref"]) in (30,31,32)
            slide=prs.slides.add_slide(blank_layout if kind in STANDARD or joint_logo else body_layout)
            for shape in list(slide.shapes):
                shape._element.getparent().remove(shape._element)
            RENDER[kind](slide,d,plan_file.parent)
            if d.get("notes"):
                slide.notes_slide.notes_text_frame.text=d["notes"]
        except (KeyError,ValueError,TypeError,OSError) as exc:
            raise ValueError(f"slide {idx} ({d.get('type','?')}): {exc}") from exc
    output.parent.mkdir(parents=True,exist_ok=True)
    tmp=None
    try:
        with tempfile.NamedTemporaryFile(dir=output.parent,suffix=".pptx",delete=False) as f:
            tmp=Path(f.name)
        prs.save(tmp)
        normalize(tmp)
        Presentation(tmp)
        tmp.replace(output)
    finally:
        if tmp and tmp.exists():
            tmp.unlink()


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan",type=Path)
    parser.add_argument("output",type=Path)
    parser.add_argument("--design",type=Path,help="Free composition and editable visual layers by page ID")
    parser.add_argument("--proofs",type=Path,help="Render individual editable page proofs in a working directory")
    parser.add_argument("--page",help="Redraw only this page ID in --proofs")
    parser.add_argument("--assemble",type=Path,help="Check current page proofs and compose the deck")
    parser.add_argument("--logic",type=Path,help="Compatibility with the v4.2 preset selector")
    parser.add_argument("--plan-only",action="store_true",help="Write the layout decision report without drawing")
    args=parser.parse_args()
    build(args.plan,args.output,args.logic,args.plan_only,design_file=args.design,
          proofs=args.proofs,page_id=args.page,assemble=args.assemble)

