"""Choose exhibits from an author's complete outline and separate reasoning pass."""
import json
from pathlib import Path
from unicodedata import east_asian_width

NAMES = {
    "converge":"多因汇聚", "branch":"总分树", "hub":"中心全景",
    "horizontal":"横向流程", "vertical":"纵向流程", "rise":"能力阶梯",
    "sides":"左右分组", "bands":"上下分组", "matrix":"双轴四象限",
    "spotlight":"主次分区", "chain":"因果链", "atlas":"四项并列",
}
RELATIONS = {"drivers":"多因一果","cause":"前因后果","process":"先后流程","progression":"递进",
             "overview":"整体与组成","parallel":"独立并列","compare":"同维对照",
             "groups":"两组并列","matrix":"双维交叉","emphasis":"主次论证","exhibit":"专用证据"}
EXHIBITS = {"native","chart","funnel","waterfall","actions","panorama","product","figure",
            "focus","sequence","timeline","case","content"}

def width(s):
    return sum(1 if east_asian_width(c) in 'WFA' else .57 for c in s)

def require(ok, message):
    if not ok:
        raise ValueError(message)

def strings(obj, *names):
    for key in names:
        require(isinstance(obj.get(key),str) and obj[key].strip(), '缺少 '+key)

def outline(data):
    strings(data['brief'],'audience','goal')
    pages=data.get('pages')
    require(isinstance(pages,list) and pages, '先写全稿逐页观点')
    seen=set()
    for index,p in enumerate(pages,1):
        strings(p,'id')
        require(p['id'] not in seen, '页 ID 重复 '+p['id'])
        seen.add(p['id'])
        if 'standard' in p:
            continue
        strings(p,'question','claim')
        require(not {'layout','relation','type','exhibit','layers','concept','prefer'} & set(p),'第一步只拆观点和证据，把逻辑和画面放到第二步')
        pts=p.get('points')
        require(isinstance(pts,list) and pts,f"第 {index} 页没有依据")
        for point in pts:
            strings(point,'title','body')
    return pages

def choose(p, logic, recent):
    rel=logic.get('relation')
    require(rel in RELATIONS, '先标明要点之间的语义关系，不能只给数量')
    strings(logic,'reason')
    pts=p['points']
    n=len(pts)
    depth=max(width(t['body']) for t in pts)
    length=max(width(t['title']) for t in pts)
    focus=p.get('focus','')
    opts=[]
    def add(key,why,condition=True):
        if condition and key not in dict(opts):opts.append((key,why))
    if rel=='exhibit':
        ex=logic['exhibit']
        require(ex.get('type') in EXHIBITS,'指定的证据页不受支持')
        return ex['type'], '按原始数据、实拍或指定参考页展示', []
    require(2<=n<=5,'概念图适合 2–5 项，请合并同义项、分层、拆页或换专用证据页')
    if rel=='drivers':
        strings(p,'focus')
        add('converge',f'{n} 个约束共同指向一个结果，右侧单独呈现其影响', n<=4)
    elif rel=='cause':
        add('chain','有明确的前因、中间机制和后果，按因果方向连接', n<=4 and length<=13 and depth<=46)
        add('vertical','纵向串联作用机制，每段保留完整解释')
    elif rel=='process':
        add('horizontal','步骤短且有顺序，按交付顺序横向推进',
            length<=int(41/n) and depth<=int(112/n) and not any('\n' in t['title'] for t in pts))
        add('vertical','纵向串联，让动作和交付说明共享一条宽行')
    elif rel=='progression':
        add('rise','逐级扩大范围或增加能力，高度只表示层级',
            n<=4 and length<=int(40/n) and depth<=int(103/n))
        add('vertical','逐层向下展开，为每一级保留详细的解释空间')
    elif rel in ('overview','parallel'):
        if p.get('image'):
            require(2<=n<=4,'有中心主图时只放 2–4 个要点，多余信息移至细节页')
            add('hub','围绕真实主体布置说明，不把组成部分画成先后步骤')
        else:
            if n==2:add('sides','并列两项共享基线，按信息量分配宽度')
            if rel=='parallel' and n==4:add('atlas','四项平级，没有共同坐标轴，按四区阅读')
            add('hub','共同主题居中，分支围绕主题展开',bool(focus) and n in (3,4) and
                max(map(width,focus.splitlines()))<=7 and len(focus.splitlines())<=2 and depth<=38 and length<=13)
            add('branch','整体与部分通过分支连接，不暗示因果',bool(focus) and (n<=4 or depth<=25))
            if n==4:add('atlas','四组证据独立呈现，不虚构坐标')
    elif rel in ('compare','groups'):
        if rel=='compare' and n==2:
            add('sides','在同一基线上对照两项，按内容多少分配空间')
        else:
            groups=logic.get('groups',[])
            require(n==4 and len(groups)==2,'两组对比需要 2 个组名和 4 个要点')
            for g in groups:strings(g,'label')
            require(sorted(j for g in groups for j in g['indices'])==[1,2,3,4] and
                    all(len(g['indices'])==2 for g in groups),'两个组应分别引用两个不同要点，编号从 1 开始')
            if max(width(g['label']) for g in groups)<=10 and length<=15 and depth<=36:
                add('bands','重点是按行对齐两组的对应项',logic.get('read_by')=='dimension')
            add('sides','每组包含两个从属要点，长文沿纵向阅读')
            if depth<=36 and length<=15 and max(width(g['label']) for g in groups)<=10 and not any(k=='bands' for k,_ in opts):
                add('bands','横向对照两个维度，分组上下排布')
    elif rel=='matrix':
        axes=logic.get('axes',{})
        require(n==4 and all(isinstance(axes.get(k),list) and len(axes[k])==2 and
                             all(isinstance(a,str) and a.strip() for a in axes[k]) and axes[k][0]!=axes[k][1]
                             for k in ['columns','rows']),'四象限必须有两条真实维度，各有两个不同取值')
        cells=logic.get('cells')
        require(isinstance(cells,list) and sorted(cells)==[1,2,3,4],'cells 按左上、右上、左下、右下列出要点序号')
        require(logic.get('highlight',1) in cells,'重点只能指向已有项')
        add('matrix','两条独立维度有明确取值，四个交叉位置均有内容')
    elif rel=='emphasis':
        require(n in (3,4) and 1<=logic.get('primary',0)<=n,'请标出 1 个主项和 2–3 个支撑项')
        add('spotlight','主项占主视觉，其余要点用于解释或举证')
    require(opts,'当前关系缺少中心概念或超出版式容量，补足 focus 或按语义重新分组')
    if any(t.get('image') for t in pts):
        require(rel in ('parallel','compare') and n==2 and all(t.get('image') for t in pts),
                '逐项配图请用双图对照或专用证据页')
    if p.get('image') and not any(k=='hub' for k,_ in opts):
        raise ValueError('主图请用 overview 或专用证据页，不能静默丢弃')
    pref=logic.get('prefer')
    if pref:
        require(pref in dict(opts),'指定构图与关系或容量不兼容')
        opts.sort(key=lambda t:t[0]!=pref)
    elif opts[0][0] in recent[-1:] and len(opts)>1 and not logic.get('read_by') and not logic.get('consistent'):
        opts[0],opts[1]=opts[1],opts[0]
        opts[0]=(opts[0][0],opts[0][1]+'，与上一页区分')
    return opts[0][0],opts[0][1],[NAMES[x] for x,_ in opts[1:]]

def split_outcome(page,spec):
    """The author may identify one original point as the common effect."""
    if 'result' not in spec:
        return page
    i=spec['result']
    require(spec['relation']=='drivers' and type(i) is int and 1<=i<=len(page['points']),
            'result 只能标明多因一果中的一个有效结果编号')
    require(not page.get('focus') and not page.get('detail'),'结果已经在原要点中，不需要再写 focus 或 detail')
    points=page['points'].copy()
    outcome=points.pop(i-1)
    require(not outcome.get('image'),'带图的结果请用专用证据页')
    return {**page,'points':points,'focus':outcome['title'],'detail':outcome['body']}

def outline_text(data):
    pages=outline(data)
    report=['# 逐页观点','', '受众  '+data['brief']['audience'],'','目标  '+data['brief']['goal'],'','## 先看整套稿讲什么','']
    for i,p in enumerate(pages,1):
        report.append(f"{i}. "+(p.get('claim') or p.get('title') or '结构页 '+str(p.get('standard'))).replace('\n',' '))
    return report

def plan(data, logic):
    pages=outline(data)
    require(isinstance(logic,dict) and set(logic)=={p['id'] for p in pages if 'standard' not in p},
            '关系稿必须与观点稿的全部正文 ID 一一对应')
    slides,history=[],[]
    report=outline_text(data)
    report+=['','## 逐页核对观点、关系和呈现方式','']
    for i,p in enumerate(pages,1):
        if 'standard' in p:
            slides.append(p);history.clear();continue
        spec=logic[p['id']]
        try:
            content=split_outcome(p,spec)
            key,why,others=choose(content,spec,history)
        except (KeyError,ValueError,TypeError) as e:raise ValueError(f"第 {i} 页 {p['id']}：{e}") from e
        default={'title':p.get('title',p['claim']),'note':p.get('note',''),'subtitle':p.get('subtitle',''),'notes':p.get('notes','')}
        if spec['relation']=='exhibit':
            d={**default,**spec['exhibit']}
        else:
            d={**content,**default,'type':'reasoned','logic':spec,'layout':key}
        slides.append(d)
        report.extend([f"### {i}. {p['claim']}",'',p['question'],''])
        for j,t in enumerate(p['points'],1):
            report.append(f"- {j}. {t['title']}　{t['body']}".replace('\n',''))
        if spec.get('result'):report.extend(['',f"第 {spec['result']} 项是结果，其余为约束。"])
        report+=['',f"**{RELATIONS[spec['relation']]} · {len(p['points'])} 项**　{spec['reason']}",'',
                 f"采用 **{NAMES.get(key,key)}**。{why}。",'']
        if others: report.extend(['同样可用的版式有'+ '、'.join(others)+'。',''])
        if spec.get('groups'):report+=['分组为'+'，'.join(g['label']+'（'+ '、'.join(map(str,g['indices']))+'）' for g in spec['groups'])+'。','']
        if history[-2:]==[key,key]:report+=['复核连续三页使用同一版式的必要性，保持可比较性时可沿用。','']
        history.append(key)
    return slides,'\n'.join(report)+'\n'

def prepare(data,logic_file):
    if not logic_file:
        raise ValueError('先完成全稿观点，再用 --design 指定逐页构图。旧版可用 --logic')
    return plan(data,json.loads(Path(logic_file).read_text(encoding='utf-8-sig')))

if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser(description='Review the full storyline before assigning layouts')
    parser.add_argument('outline',type=Path)
    args=parser.parse_args()
    data=json.loads(args.outline.read_text(encoding='utf-8-sig'))
    print('\n'.join(outline_text(data)))
