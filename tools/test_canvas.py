"""Exercise open compositions using synthetic contents only, no network and no editor."""
import json,sys,re,tempfile,hashlib
from pathlib import Path
from copy import deepcopy
from zipfile import ZipFile
from lxml import etree as ET
root=Path(sys.argv[1] if len(sys.argv)>1 else '.').resolve()
sys.path.insert(0,str(root/'scripts'))
import render,canvas,compose,story,inventory
def bad(f):
    try:f()
    except ValueError:return
    raise AssertionError('invalid input accepted')
def sha(f):return hashlib.sha256(f.read_bytes()).hexdigest()
def check_slide(f,i):
    with ZipFile(f) as z:
        return ET.fromstring(z.read(f'ppt/slides/slide{i}.xml'))
raw=(root/'references/canvas.md').read_text('utf8')
a,d=[json.loads(x) for x in re.findall(r'```json\n(.*?)```',raw,re.S)]
p=a['pages'][0]
with tempfile.TemporaryDirectory() as tmp:
    base=Path(tmp)
    o,design,f,proofs=[base/i for i in ('outline.json','design.json','deck.pptx','proofs')]
    def make(**kwargs):
        o.write_text(json.dumps(a,ensure_ascii=False),'utf8')
        design.write_text(json.dumps(d,ensure_ascii=False),'utf8')
        render.build(o,f,design_file=design,**kwargs)
    make(plan_only=True)
    assert not f.exists() and f.with_suffix('.plan.md').exists()
    basepage=deepcopy(d['hand'])
    make(proofs=proofs)
    make(assemble=proofs)
    assert len(check_slide(f,1).findall('.//'+canvas.tag('p:pic')))==2
    sig=sha(f)
    d['hand']['layers'][0]['box'][0]=45
    bad(lambda:make(assemble=proofs))
    assert sha(f)==sig
    d['hand']=deepcopy(basepage)
    del d['hand']['layers'][-1]
    bad(lambda:make(plan_only=True))
    d['hand']=deepcopy(basepage)
    d['hand']['layers'][0]['box']=[810,20,110,20]
    bad(lambda:make(plan_only=True))
    d['hand']=deepcopy(basepage)
    bad(lambda:make(page_id='missing',proofs=proofs))
    bad(lambda:compose.plan(a,{'bad':basepage},base))
    for limit,y in [([10,10],11),([20,0],0),([10,10],float('inf'))]:
        d['hand']['layers'].append(dict(box=[120,180,120,50],path=[['M',0,0],['C',1,1,5,y,6,0]],view=limit,stroke='97B3FF'))
        bad(lambda:make(plan_only=True))
        d['hand']['layers'].pop()
    # Unnamed relationships, one and seven observations, freehand paths, arbitrary layouts.
    for n in [1,7]:
        key='page'+str(n)
        a['pages'].append(dict(id=key,question='为什么归在一起？',claim='把同一段讨论标在对应位置',points=[
            dict(title=f'发言 {j}',body='示例') for j in range(n)]))
        layers=[dict(text='{{'+str(j+1)+'.title}}',box=[80+112*j,115+j*16,106,40],size=16) for j in range(n)]
        layers+=[dict(path=[['M',0,700],['C',300,10,500,990,1000,400]],box=[130,165,650,249],stroke='97B3FF')]
        d[key]=dict(concept='把原话放在现场记录的相应位置',logic='对话中交叠的疑问',reading='从左到右追踪问题',layers=layers)
    a['pages']+=[dict(id='symbols',question='审核图形',claim='图形目录',points=[dict(title='抽检',body='可编辑')])]
    d['symbols']=dict(logic='图形核对',reading='逐项查看',concept='检查完整性',layers=[
        dict(icon=k,box=[50+i%7*120,100+i//7*72,31,31]) for i,k in enumerate(canvas.SYMBOLS)]+[
        dict(text='{{1.body}}',box=[50,465,300,30],size=16,paint=dict(stops=[[0,'3F66F6'],[1,'9AEAFF']]))])
    make(proofs=proofs)
    first=sha(proofs/'001.pptx')
    d['page7']['layers'][0]['box'][1]+=5
    bad(lambda:make(assemble=proofs))
    make(proofs=proofs,page_id='page7')
    assert first==sha(proofs/'001.pptx')
    make(assemble=proofs)
    assert len(render.Presentation(f).slides)==4
    for i in range(1,5):
        r=check_slide(f,i)
        assert ET.tostring(r)==ET.tostring(check_slide(proofs/f'{i:03}.pptx',1))
        ids=[c.get('id') for c in r.iter(canvas.tag('p:cNvPr'))]
        assert len(set(ids))==len(ids)
        assert all(node.get('typeface')=='Microsoft YaHei' for tag in ('a:latin','a:ea','a:cs') for node in r.iter(canvas.tag(tag)))
    assert len(list(r.iter(canvas.tag('a:custGeom'))))==len(canvas.SYMBOLS)==35
    assert sum(row[0]=='图标' for row in inventory.inventory())==35
    assert len(list(r.iter(canvas.tag('a:gradFill'))))>=1
    print('OK: custom relationships, one and seven independent observations, arbitrary paths, 35 editable icons, colors, photos, content reference checks, protected logo, stale proof refusal, selective redraw and identical XML in assembled deck')
