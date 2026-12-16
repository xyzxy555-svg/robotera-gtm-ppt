"""List real source images and editable symbols. No downloading, uploading or automatic substitution."""
from pathlib import Path
import json, argparse
from PIL import Image

assets=Path(__file__).resolve().parents[1]/'assets'
labels={
 'assembly.png':'P19 物流全景插图，收转运派全线',
 'fixed.png':'P11 M7 固定式立柱，产品原图',
 'mobile.png':'P11 W7 移动底盘，产品原图',
 'biped.png':'P10 双足整机，产品原图',
 'hand-palm.png':'P12 灵巧手掌面，产品原图','hand-back.png':'P12 灵巧手手背，产品原图',
 'cover-robot.png':'P1 抱箱机器人，主视觉','workcell.jpg':'P23 实拍，供包抓取与输送线，限该场景',
 'white-logo.png':'品牌白标，正文母版已有标志',
 'contents-bg.jpg':'目录背景','cover-bg.jpg':'封面背景','closing-bg.jpg':'封底背景',
 'chapter-company.jpg':'公司章节','chapter-case.jpg':'案例章节','chapter-insight.jpg':'行业章节','chapter-solution.jpg':'方案章节'
}
def inventory(folders=()):
    symbols=json.loads((assets/'symbols.json').read_text('utf8'))
    for name,(meaning,_) in symbols.items():yield '图标',name,meaning
    for folder in [assets,*folders]:
        for p in sorted(folder.iterdir()):
            if not p.is_file() or p.suffix.lower() not in ('.png','.jpeg','.jpg'):continue
            if folder==assets:
                source=labels.get(p.name)
                if p.name.startswith('sf-'):source='P32 顺丰实拍，仅顺丰，列/行/帧依次见文件名'
                if p.name.startswith('postal-'):source='P30 邮政实拍，仅邮政'
                if not source:continue
                ref='@'+p.name
            else:source='项目图，先核对来源、主体与授权';ref=str(p)
            try:
                with Image.open(p) as im:
                    alpha='透明通道' if 'A' in im.getbands() else '整幅'
                    yield f'{im.width}×{im.height} {alpha}',ref,source
            except OSError:yield '无法读取',ref,source
if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('folders',type=Path,nargs='*',help='Only explicitly listed directories, without recursion')
    parser.add_argument('--find',default='')
    opts=parser.parse_args()
    for row in inventory(opts.folders):
        if opts.find.casefold() in ' '.join(row).casefold():print(*row,sep='\t')
