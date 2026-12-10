#!/usr/bin/env python3
"""Install the documented archival Serebrennikov portrait, using an original photo."""
from pathlib import Path
from urllib.request import Request, urlopen
import sys, tempfile, subprocess, shutil, struct, re
ROOT = Path(__file__).resolve().parent
URL = 'https://upload.wikimedia.org/wikipedia/commons/5/5d/%D0%A1%D0%B5%D1%80%D0%B5%D0%B1%D1%80%D0%B5%D0%BD%D0%BD%D0%B8%D0%BA%D0%BE%D0%B2_%D0%98.%D0%98._%D0%B2_1930-%D0%B5.png'
ALT = 'https://upload.wikimedia.org/wikipedia/commons/2/28/%D0%98%D0%B2%D0%B0%D0%BD_%D0%98%D0%BD%D0%BD%D0%BE%D0%BA%D0%B5%D0%BD%D1%82%D1%8C%D0%B5%D0%B2%D0%B8%D1%87_%D0%A1%D0%B5%D1%80%D0%B5%D0%B1%D1%80%D0%B5%D0%BD%D0%BD%D0%B8%D0%BA%D0%BE%D0%B2.jpg'
SPRITE='GFX_SP87_portrait_serebrennikov'
DEST=ROOT/'gfx/leaders/FER/SP87_serebrennikov.tga'
# Mac fallback: sips converts the actual photograph to BMP; this reads ordinary uncompressed BMPs and exports a 24-bit TGA.
def mac_convert(source, dest, tmp):
    if not shutil.which('sips'):
        raise RuntimeError('Install Pillow: python3 -m pip install Pillow, or use macOS sips.')
    bmp=tmp/'source.bmp'
    subprocess.run(['sips','-s','format','bmp',str(source),'--out',str(bmp)],check=True,stdout=subprocess.DEVNULL)
    data=bmp.read_bytes()
    if data[:2]!=b'BM' or len(data)<54: raise ValueError('Not a BMP')
    off=struct.unpack_from('<I',data,10)[0]; w,h=struct.unpack_from('<ii',data,18); bpp=struct.unpack_from('<H',data,28)[0]; comp=struct.unpack_from('<I',data,30)[0]
    if w<=0 or not h or bpp not in (24,32) or comp not in (0,3): raise ValueError('Unsupported BMP layout; install Pillow.')
    H=abs(h); stride=((w*bpp+31)//32)*4; px=bpp//8
    targetw,targeth=156,210
    cw=min(w,H*targetw/targeth); ch=min(H,w*targeth/targetw); left=(w-cw)/2; top=0.22*(H-ch)
    raw=bytearray()
    for y in range(targeth):
        sy=min(H-1,int(top+(y+.5)*ch/targeth)); sy=H-1-sy if h>0 else sy
        for x in range(targetw):
            sx=min(w-1,int(left+(x+.5)*cw/targetw)); i=off+sy*stride+sx*px; raw+=data[i:i+3]
    if len(raw)!=targetw*targeth*3: raise ValueError('Truncated BMP')
    dest.write_bytes(struct.pack('<BBBHHBHHHHBB',0,0,2,0,0,0,0,0,targetw,targeth,24,32)+raw)
def main():
    with tempfile.TemporaryDirectory() as d:
        tmp=Path(d); source=Path(sys.argv[1]).expanduser() if len(sys.argv)>1 else None
        if source is None:
            for u in (URL,ALT):
                try:
                    request=Request(u,headers={'User-Agent':'SixtusPeacePortraitInstaller/1.0 (historical public-domain portrait)'})
                    with urlopen(request,timeout=25) as r: data=r.read(10_000_001)
                    if len(data)>10_000_000 or not data.startswith((b'\x89PNG\r\n\x1a\n',b'\xff\xd8')): raise ValueError('Unexpected download format')
                    source=tmp/('source.png' if data.startswith(b'\x89PNG') else 'source.jpg'); source.write_bytes(data); break
                except Exception as e: print('Download attempt failed:',e)
            if source is None: raise RuntimeError('Download the photograph manually and pass its path to this script.')
        if not source.is_file(): raise FileNotFoundError(source)
        out=tmp/'portrait.tga'
        try:
            from PIL import Image, ImageOps
        except ImportError:
            mac_convert(source,out,tmp)
        else:
            with Image.open(source) as im:
                im=ImageOps.exif_transpose(im).convert('RGB')
                im=ImageOps.fit(im,(156,210),Image.Resampling.LANCZOS,centering=(0.5,0.22)); im.save(out)
        character=ROOT/'common/characters/sp84_fer.txt'; text=character.read_text(encoding='utf-8')
        lines=text.splitlines(keepends=True); indices=[i for i,l in enumerate(lines) if re.search(r'^\s*SP84_FER_serebrennikov\s*=',l)]; assert len(indices)==1, 'Character definition not found'
        i=indices[0]; lines[i]=lines[i].replace('GFX_portrait_generic_land_europe_1',SPRITE)
        if SPRITE not in lines[i]: raise RuntimeError('Unexpected portrait definition')
        DEST.parent.mkdir(parents=True,exist_ok=True); shutil.copyfile(out,DEST)
        (ROOT/'interface/sp87_fer_portrait.gfx').write_text('spriteTypes = {\n spriteType = { name = "'+SPRITE+'" texturefile = "gfx/leaders/FER/SP87_serebrennikov.tga" }\n}\n',encoding='utf-8')
        character.write_text(''.join(lines),encoding='utf-8')
        print('Serebrennikov portrait installed:',DEST)
if __name__=='__main__':
    try: main()
    except Exception as e:
        print('Portrait installation failed:',e,file=sys.stderr); sys.exit(1)
