"""Compile freely art-directed pages. The argument, relationships and geometry have separate jobs."""
import json,re,hashlib
from pathlib import Path
if __package__:
    from . import story,canvas
    from .standard import image_path,ASSETS
else:
    import story, canvas
    from standard import image_path,ASSETS

require=story.require
read=lambda p:json.loads(p.read_text("utf-8-sig"))
token=re.compile(r'\{\{(claim|title|subtitle|note|[1-9]\d*\.(?:title|body))\}\}')

def compile_page(page,design,folder):
    story.strings(design,'logic','concept','reading')
    require('layout' not in design and 'prefer' not in design,'自定义构图用图层表达，移除预设版式编号')
    default=dict(title=page.get('title',page['claim']),subtitle=page.get('subtitle',''),
                 note=page.get('note',''),notes=page.get('notes',''))
    if 'exhibit' in design:
        ex=design['exhibit']
        require('layers' not in design and ex.get('type') in story.EXHIBITS,
            '独立的原稿、数据图等证据页用 exhibit，自由绘制用 layers')
        return {**default,**ex},[]
    stack=design.get('layers')
    require(isinstance(stack,list) and stack,'缺少自由构图图层')
    pts=page["points"]
    covered=set()
    def replace(m):
        value=m.group(1)
        if '.' not in value:return page.get(value,default.get(value,''))
        n,field=value.split('.')
        j=int(n)
        require(j<=len(pts),'要点编号超界 '+n)
        covered.add(j)
        return pts[j-1][field]
    compiled=[]
    hints=[]
    boxes=[]
    for idx,layer in enumerate(stack,1):
        o=dict(layer)
        kinds=set(o)&{'icon','text','image','shape','path','line'}
        require(len(kinds)==1,f'检查第 {idx} 层的绘制对象类型')
        if 'text' in o:
            o['text']=token.sub(replace,o['text'])
            require(o['text'].strip() and '{{' not in o['text'],f'第 {idx} 层检查文字引用')
        if 'icon' in o:
            require(o['icon'] in canvas.SYMBOLS,'未收录图标 '+o['icon'])
        if 'image' in o:
            story.strings(o,'source')
            require(image_path(folder,o['image']).is_file(),'缺图 '+o['image'])
        for n in o.get("uses",[]):
            require(type(n) is int and 1<=n<=len(pts),'uses 应指向本页要点')
            require(bool(kinds & {'text','image','path','line','shape'}),'图标不能单独充当证据')
            covered.add(n)
        x,y,w,h=canvas.bounds(o)
        if 'text' in o:
            for num,(a,b,c,d) in boxes:
                if min(x+w,a+c)-max(x,a)>2 and min(y+h,b+d)-max(y,b)>2:
                    hints.append(f'放大核对文字图层 {num} 和 {idx} 的交叠')
            boxes.append((idx,(x,y,w,h)))
        compiled.append(o)
    missing=set(range(1,len(pts)+1))-covered
    require(not missing,'未落实的要点 '+str(sorted(missing))+'，用文字引用或 uses 关联实际内容')
    if design.get("header",True):
        header=[dict(text=default['title'],name='Title',size=30,box=[47.5,29,770,48])]
        if default['subtitle']:header.append(dict(text=default['subtitle'],name='Subtitle',size=15,color='C3CDDC',box=[48,84,864,27]))
        if default['note']:header.append(dict(text=default['note'],name='来源',size=10.5,color='AFBDCF',box=[48,506,862,22]))
        for layer in header:
            x,y,w,h=layer['box']
            for i,(a,b,c,d) in boxes:
                if min(x+w,a+c)-max(x,a)>2 and min(y+h,b+d)-max(y,b)>2:
                    hints.append(f'复核文字图层 {i} 和 {layer["name"]} 的交叠')
        compiled+=header
    else:
        require(any(o.get('name')=='Title' and o.get('text') for o in compiled),'自定义标题请用 name 为 Title 的文字')
    if not any('image' in o or 'path' in o or 'line' in o for o in compiled):
        hints.append('缩小检查视觉主体是否成立，若只有几组大字，回到内容重新构图')
    return dict(type='canvas',layers=compiled,notes=default['notes']),hints

def plan(data,design,folder):
    pages=story.outline(data)
    require(isinstance(design,dict) and set(design)=={p['id'] for p in pages if 'standard' not in p},
            '设计稿需与全稿正文的 id 一一对应')
    output=[]
    lines=story.outline_text(data)+['','## 每一页如何表达','']
    last=None
    for i,page in enumerate(pages,1):
        key=page['id']
        if 'standard' in page:
            output.append(page)
            last=None
            continue
        d=design[key]
        try:item,hints=compile_page(page,d,folder)
        except (KeyError,TypeError,ValueError,IndexError) as exc:
            raise ValueError(f'第 {i} 页 {key} / {exc}') from exc
        output.append(item)
        lines.extend([f'### {i}. {page["claim"]}','',page["question"],''])
        lines.extend(['- '+p['title']+'　'+p['body'].replace('\n','') for p in page['points']])
        lines.append('')
        for field,label in [('logic','关系'),('concept','画面构思'),('reference','借鉴手法'),
                ('alternative','方案取舍'),('reading','阅读动线'),('check','复核重点')]:
            if d.get(field):lines.extend(['**'+label+'**　'+d[field],''])
        for o in d.get('layers',[]):
            if 'image' in o:lines.extend(['配图　'+o['source'],''])
        forms=[(o.get('box'),next(iter(set(o)&{'text','image','icon','line','shape','path'}),''))
               for o in d.get('layers',[])]
        if forms and forms==last:hints.append('相邻页构图相同，请确认是否需要逐项对读')
        last=forms
        if hints:lines+=['- '+m for m in hints]+['']
    return output,'\n'.join(lines)+'\n'

def digest(item,folder,context):
    # Bind a proof to its content and the actual image bytes, not just filenames.
    h=hashlib.sha256(json.dumps([item,context],sort_keys=True,ensure_ascii=False).encode())
    for path in (ASSETS/'black-theme.pptx',ASSETS/'symbols.json',Path(__file__),Path(canvas.__file__),Path(__file__).with_name('render.py')):
        h.update(path.read_bytes())
    def visit(node):
        if isinstance(node,list):
            for value in node:visit(value)
        if isinstance(node,dict):
            for key,value in node.items():
                if key in ('image','file','photo','picture','background','robot','logo','qr') and isinstance(value,str):
                    source=image_path(folder,value)
                    if source.is_file():h.update(source.read_bytes())
                elif key=='photos' and isinstance(value,dict):
                    for v in value.values():h.update((folder/v).read_bytes())
                else:visit(value)
    visit(item)
    return h.hexdigest()

def run(plan_file,output,design_file,plan_only,proofs,page_id,assemble,emit):
    data=read(plan_file)
    design=read(design_file)
    scenes,report=plan(data,design,plan_file.parent)
    require(not (proofs and assemble),'请分别执行试画与合稿')
    require(not page_id or proofs,'单页重画请指定 --proofs')
    require(not plan_only or not (proofs or assemble),'只看构思时请勿同时指定试画或合稿')
    output.parent.mkdir(parents=True,exist_ok=True)
    report_path=output.with_suffix('.plan.md')
    report_path.write_text(report,'utf8')
    print(report_path)
    if plan_only:return
    if not proofs and not assemble:
        return emit(scenes,output)
    directory=proofs or assemble
    if proofs:directory.mkdir(parents=True,exist_ok=True)
    manifest=directory/'proofs.json'
    indexed=read(manifest) if manifest.exists() else {}
    ids=[p['id'] for p in data['pages']]
    require(not page_id or page_id in ids,'找不到指定页')
    for i,(p,s) in enumerate(zip(data['pages'],scenes),1):
        key=p['id']
        if page_id and key!=page_id:continue
        stamp=digest(s,plan_file.parent,[p,design.get(key)])
        dest=directory/f'{i:03}.pptx'
        require(dest.resolve()!=output.resolve(),'试画文件与整稿请使用不同路径')
        if proofs:emit([s],dest)
        require(dest.is_file(),'请先试画第 '+str(i)+' 页')
        record=dict(file=dest.name,content=stamp,proof=hashlib.sha256(dest.read_bytes()).hexdigest())
        if proofs:
            indexed[key]=record
            print(dest)
        else:
            require(indexed.get(key)==record,f'第 {i} 页试样与当前内容不一致，请先单页重画和复核')
    if proofs:
        manifest.write_text(json.dumps({k:indexed[k] for k in ids if k in indexed},ensure_ascii=False,indent=2),'utf8')
    else:
        # Redraw from identical layers, retaining native objects and theme inheritance.
        emit(scenes,output)
