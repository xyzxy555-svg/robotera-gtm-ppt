"""Re-use foreground groups and their original transforms from the logistics deck."""
from pathlib import Path
from pptx.oxml import parse_xml
from pptx.oxml.ns import qn
from io import BytesIO
import gzip

ROOT=Path(__file__).resolve().parents[1]/'assets'/'native'

def _page(ref):
    from pypdf import PdfReader
    start,end=next((a,b) for a,b in ((1,9),(10,16),(17,22),(23,27),(28,34)) if a<=ref<=b)
    path=ROOT.parent/f"logistics-{start:02d}-{end:02d}.pdf"
    return PdfReader(path).pages[ref-start]

def _picture(page,key):
    item=page.images[key]
    if item.data.startswith((b"\x89PNG",b"\xff\xd8")) and item.image.mode in ("RGB","L"):
        return BytesIO(item.data)
    data=BytesIO()
    item.image.save(data,format="PNG")
    data.seek(0)
    return data

def native(slide,d,base):
    ref=int(d['ref'])
    path=ROOT/f'{ref}.xml'
    tree=parse_xml(path.read_bytes() if path.exists() else gzip.decompress(path.with_suffix('.xml.gz').read_bytes()))
    page=None
    edits=dict(d.get('text',{}))
    photos=dict(d.get('photos',{}))
    if not d.get('reuse_original') and not (edits or photos):
        raise ValueError("provide replacements or explicitly confirm reuse_original")
    for sp in tree.xpath('.//p:sp'):
        key=sp[0][0].get('id')
        if key not in edits:continue
        value=edits.pop(key)
        runs=sp.xpath('./p:txBody/a:p/a:r/a:t')
        if not runs:raise ValueError('empty text shape '+key)
        old=''.join(t.text or '' for t in runs)
        if isinstance(value,dict):
            for src,dst in value.items():
                hit=[t for t in runs if src in (t.text or '')]
                if not hit:raise ValueError('no single run contains '+src)
                for t in hit:t.text=t.text.replace(src,dst)
        else:
            runs[0].text=value
            for t in runs[1:]:t.text=''
            for par in sp.xpath('./p:txBody/a:p')[1:]:par.getparent().remove(par)
            for br in sp.xpath('./p:txBody/a:p/a:br'):br.getparent().remove(br)
        sp[0][0].set('name','文字 '+key)
    for pic in tree.xpath('.//p:pic'):
        key=pic[0][0].get('id')
        blip=pic.xpath('./p:blipFill/a:blip')[0]
        source=blip.get(qn('r:embed'))
        if key in photos:
            img=str(base/photos.pop(key))
            pic[0][0].set('name','图片 '+key)
        else:
            if page is None:page=_page(ref)
            img=_picture(page,source)
        _,rid=slide.part.get_or_add_image_part(img)
        blip.set(qn('r:embed'),rid)
    if edits or photos:raise ValueError(f'unknown field: {list(edits)+list(photos)}')
    for child in list(tree)[2:]:
        if child.tag!=qn('p:extLst'):slide.shapes._spTree.insert_element_before(child,'p:extLst')
