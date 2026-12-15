from pathlib import Path
import sys,json,zipfile
from copy import deepcopy
from lxml import etree as E
root=Path(sys.argv[1]).resolve()
sys.path.insert(0,str(root/'scripts'))
import story,render
ref=root/'references'
read=lambda path:json.loads(path.read_text('utf8'))
o=read(ref/'outline.json')
l=read(ref/'relations.json')
slides,report=story.plan(o,l)
assert {s['layout'] for s in slides}==set(story.NAMES)
assert len({s['layout'] for s in slides if len(s['points'])==3})>=5
assert len({s['layout'] for s in slides if len(s['points'])==4})>=5
def bad(fn):
    try:fn()
    except ValueError:return
    raise AssertionError('unsafe layout accepted')
p=o['pages'][0]
def decide(rel,point=p,recent=[],**kw):
    return story.choose(point,dict(relation=rel,reason='test',**kw),recent)[0]
assert decide('process')=='horizontal'
assert decide('process',recent=['horizontal'])=='vertical'
assert decide('process',recent=['horizontal'],consistent=True)=='horizontal'
assert decide('progression')=='rise'
assert decide('cause')=='chain'
assert decide('emphasis',primary=2)=='spotlight'
assert decide('overview',{**p,'focus':'流程构成'})=='hub'
assert decide('process',o['pages'][8])=='vertical'
bad(lambda:decide('matrix',o['pages'][3]))
bad(lambda:decide('process',prefer='atlas'))
bad(lambda:decide('parallel'))
bad(lambda:story.plan(o,{}))
bad(lambda:story.plan(dict(brief=o['brief'],pages=[p,p]),l))
bad(lambda:story.plan(dict(brief=o['brief'],pages=[dict(p,layout='sides')]),l))
bad(lambda:decide('groups',o['pages'][3],groups=[dict(label='a',indices=[1,2]),dict(label='b',indices=[2,3])]))
bad(lambda:render.cases(None,{'items':p['points']},None))
bad(lambda:story.plan(dict(brief=o['brief'],pages=[p]),{p['id']:dict(relation='drivers',result=4,reason='example')}))
sl,report=story.plan(dict(brief=o['brief'],pages=[p]),{p['id']:dict(relation='drivers',result=2,reason='example')})
assert sl[0]['layout']=='converge' and sl[0]['points']==p['points'][::2] and sl[0]['focus']==p['points'][1]['title']
s,r=story.plan(dict(brief=o['brief'],pages=[dict(id='f',standard=1),p,dict(id='end',standard=34)]),{p['id']:dict(relation='exhibit',reason='test',exhibit=dict(type='chart'))})
assert [s[0]['standard'],s[1]['type'],s[2]['standard']]==[1,'chart',34]
print('OK: 12 layouts, 3/4-point relationship changes, missing/duplicate IDs, grouping, invalid matrix, cause/result, legacy case guard and mixed deck')
if len(sys.argv)>2:
    output=Path(sys.argv[2]).resolve()
    render.build(ref/'outline.json',output,ref/'relations.json')
    deck=render.Presentation(output)
    assert len(deck.slides)==12
    for i,slide in enumerate(deck.slides):
        assert slide.slide_layout.name=='标题与项目符号'
        words=''.join(t.text or '' for t in slide._element.xpath('.//a:t'))
        for point in slides[i]['points']:
            for role in ('body','title'):
                assert point[role].replace('\n','') in words,(i,point)
        assert not [s for s in slide.shapes if s.left < -1 or s.top < -1 or s.left+s.width>deck.slide_width+2 or s.top+s.height>deck.slide_height+2]
        assert all(x.get('typeface')=='Microsoft YaHei' for x in slide._element.xpath('.//a:latin|.//a:ea|.//a:cs'))
        assert len(slide._element.xpath('.//a:t'))>=5
    print('OK: 12 editable slides, bounds, brand layout, fonts and every point')
