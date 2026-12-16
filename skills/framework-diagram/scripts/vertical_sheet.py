"""Put all rendered level diagrams and headings on one standalone vector sheet."""
import base64
import os
import shutil
import subprocess
import textwrap
import xml.etree.ElementTree as ET
from pathlib import Path


def compose(roadmap, out_dir, formats, dpi):
    out = Path(out_dir)
    root = ET.Element('svg', xmlns='http://www.w3.org/2000/svg', attrib={'xmlns:xlink':'http://www.w3.org/1999/xlink'})
    images = []
    for level in roadmap['levels']:
        data = (out / (level['id']+'.svg')).read_bytes()
        _, _, width, height = map(float, ET.fromstring(data).attrib['viewBox'].replace(',', ' ').split())
        images.append((level, data, width, height))
    w = max(720, max(im[2] for im in images))

    def label(text, y, size):
        for line in textwrap.wrap(text, max(1,int(w/(1.1*size)))):
            ET.SubElement(root,'text',x='24',y=str(y),fill='#234b66',attrib={'font-family':'Microsoft YaHei, sans-serif','font-size':str(size)}).text=line
            y+=size*1.5
        return y

    ET.SubElement(root,'rect',width='100%',height='100%',fill='white')
    y=label(roadmap.get('title') or 'Roadmap',32,19)+8
    for level,raw,iw,ih in images:
        ET.SubElement(root,'line',x1='24',x2=str(w+24),y1=str(y),y2=str(y),stroke='#b4c4d1')
        y=label(level['id']+'   '+(level.get('title') or ''),y+22,14)
        y=label(level.get('claim') or '',y,10)
        ET.SubElement(root,'image',x='24',y=str(y),width=str(w),height=str(ih*w/iw),attrib={'xlink:href':'data:image/svg+xml;base64,'+base64.b64encode(raw).decode('ascii')})
        y+=ih*w/iw+20
    root.attrib.update(width=f'{w+48}pt',height=f'{y}pt',viewBox=f'0 0 {w+48} {y}')
    path=out/'overview.svg'; ET.ElementTree(root).write(path,encoding='utf-8',xml_declaration=True)
    outputs={'svg':path.name}
    for fmt in ('png','pdf'):
        if fmt not in formats: continue
        local=Path(os.environ.get('ProgramFiles',''))/'Inkscape/bin/inkscape.exe'
        exe=str(local) if local.is_file() else shutil.which('inkscape')
        if not exe: raise RuntimeError('Inkscape is required for overview.'+fmt)
        dest=path.with_suffix('.'+fmt)
        subprocess.run([exe,str(path),'--export-filename='+str(dest),'--export-dpi='+str(dpi)],check=True)
        outputs[fmt]=dest.name
    return outputs
