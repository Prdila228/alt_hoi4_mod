#!/usr/bin/env python3
"""Use actual installed HOI4 textures. Changes ONLY two mod .gfx files.
No downloads, image generation, game file edits or gameplay script changes.
Usage: python3 IMPORT_VANILLA_SOVIET_ART.py [path/to/Hearts of Iron IV]
"""
from pathlib import Path
import json, re, sys, zipfile
mod=Path(__file__).resolve().parent
cfg=json.loads((mod/'SP82_NATIVE_ASSET_MAP.json').read_text(encoding='utf-8'))
steam=[Path.home()/'Library/Application Support/Steam',Path.home()/'.local/share/Steam',Path.home()/'.steam/steam',Path('C:/Program Files (x86)/Steam')]
candidates=[]
for st in steam:
    candidates.append(st/'steamapps/common/Hearts of Iron IV')
    vdf=st/'steamapps/libraryfolders.vdf'
    if vdf.is_file():
        for path in re.findall(r'"path"\s*"([^"\n]+)"',vdf.read_text(errors='replace')):
            candidates.append(Path(path.replace('\\\\','\\'))/'steamapps/common/Hearts of Iron IV')
game=Path(sys.argv[1]).expanduser() if len(sys.argv)>1 else next((p for p in candidates if (p/'interface').is_dir()),None)
if not game or not (game/'interface').is_dir():
    sys.exit('HOI4 not found. Run again with the full path to your Hearts of Iron IV directory.')
print('Using',game)
# Base game first. Integrated content is included; paid DLC only if the launcher configuration is found.
roots=[game]; archives=[]
for folder in (game/'integrated_dlc',):
    if folder.is_dir():
        roots.extend(sorted(p for p in folder.iterdir() if p.is_dir()))
        archives.extend(sorted(folder.glob('*.zip')))
settings=[Path.home()/'Documents/Paradox Interactive/Hearts of Iron IV/dlc_load.json',Path.home()/'.local/share/Paradox Interactive/Hearts of Iron IV/dlc_load.json']
settings_file=next((p for p in settings if p.is_file()),None)
if settings_file and (game/'dlc').is_dir():
    try:
        disabled=json.loads(settings_file.read_text()).get('disabled_dlcs',[])
        for p in sorted((game/'dlc').iterdir()):
            if p.is_dir() and not any(p.name in d.replace('\\','/') for d in disabled): roots.append(p)
    except (OSError,ValueError,TypeError): pass
for root in roots[1:]: archives.extend(sorted(root.glob('*.zip')))
zipfiles=[]; zipnames=set()
for p in dict.fromkeys(archives):
    try:
        z=zipfile.ZipFile(p); zipfiles.append(z); zipnames.update(n.replace('\\','/') for n in z.namelist())
    except (OSError,zipfile.BadZipFile): pass

def texture_exists(path):
    p=path.replace('\\','/').replace('//','/').lstrip('/')
    return p in zipnames or any((root/p).is_file() for root in roots)
# SpriteType blocks in normal game art files are flat. Remove comments outside quoted strings.
comment=re.compile(r'"(?:\\.|[^"\\])*"|#[^\n]*')
blockpat=re.compile(r'\bspriteType\s*=\s*\{[^{}]*\}',re.I|re.S)
namepat=re.compile(r'\bname\s*=\s*(?:"([^"]+)"|([^\s{}]+))',re.I)
texpat=re.compile(r'\btexturefile\s*=\s*(?:"([^"]+)"|([^\s{}]+))',re.I)
def field(m): return m.group(1) or m.group(2)
all_sprites={}
def ingest(raw):
    raw=comment.sub(lambda m:'' if m.group().startswith('#') else m.group(),raw)
    for match in blockpat.finditer(raw):
        block=match.group(); n=namepat.search(block); t=texpat.search(block)
        if not n or not t: continue
        name=field(n); tex=field(t)
        if not texture_exists(tex): continue
        all_sprites.setdefault(name.lower(),(name,block))
for root in roots:
    if (root/'interface').is_dir():
        for f in sorted((root/'interface').rglob('*.gfx')):
            try: ingest(f.read_text(encoding='utf-8-sig',errors='replace'))
            except OSError: pass
for z in zipfiles:
    for name in sorted(z.namelist()):
        if name.startswith('interface/') and name.lower().endswith('.gfx'):
            try: ingest(z.read(name).decode('utf-8-sig',errors='replace'))
            except (OSError,KeyError): pass

def renamed(block,new):
    return ' '+namepat.sub(lambda _:f'name = "{new}"',block,count=1)
def save(path,items):
    text='spriteTypes = {\n'+'\n'.join(items)+'\n}\n'
    tmp=path.with_suffix('.tmp'); tmp.write_text(text,encoding='utf-8'); tmp.replace(path)
# No generated textures. Generic sprites are left to vanilla fallback; aliases only exist for valid textures.
tech={}
for tag in ('RSF','WHT'):
    for name,filename in cfg['base'].items():
        tex='gfx/interface/technologies/'+filename
        if texture_exists(tex):
            n=f'GFX_{tag}_{name}';tech[n.lower()]=f' spriteType = {{ name = "{n}" texturefile = "{tex}" }}'
count=0
for name,block in all_sprites.values():
    tex=field(texpat.search(block)).replace('\\','/').lower()
    if not any(x in tex for x in ('/technologies/','/equipmentdesigner/','/archetypes/','/subuniticons/','/uniticons/','/counters/')): continue
    if not re.search(r'(?:^|_)SOV(?:_|$)',name,re.I): continue
    for tag in ('RSF','WHT'):
        n=re.sub(r'(?<=_)SOV(?=_|$)',tag,name,count=1,flags=re.I)
        if n==name: continue
        tech[n.lower()]=renamed(block,n);count+=1
if not tech:
    sys.exit('No Soviet equipment sprites found. Existing aliases have NOT been changed.')
save(mod/'interface/sp82_vanilla_equipment.gfx',tech.values())
# Use exact named portraits only. Existing bundled role icons remain if no match exists.
advisors=[]; matches=[]; missing=[]
for key,names in cfg['characters'].items():
    tag='RSF' if key in ['rykov','tomsky','sokolnikov','kollontai','tupolev','tukhachevsky','shaposhnikov','zhukov','rokossovsky','konev','vasilevsky'] else 'WHT'
    alias=f'GFX_SP82_advisor_{tag}_{key}'
    candidates=[]
    for name in names:
        candidates.extend([f'gfx_idea_{name}',f'gfx_idea_sov_{name}',f'gfx_portrait_sov_{name}_small',f'gfx_portrait_{name}_small'])
    source=next((all_sprites[n] for n in candidates if n in all_sprites),None)
    if source:
        advisors.append(renamed(source[1],alias));matches.append(key)
    else:
        fallback=cfg['fallback_small'][key].removeprefix('GFX_idea_')
        advisors.append(f' spriteType = {{ name = "{alias}" texturefile = "gfx/interface/sp36/{fallback}.dds" }}');missing.append(key)
save(mod/'interface/sp82_advisor_art.gfx',advisors)
for z in zipfiles: z.close()
print(f'Installed {count} Soviet sprite aliases ({len(tech)} total), {len(matches)} exact advisor portraits.')
print('Existing role icons retained for:',', '.join(missing) or 'none')
print('Restart HOI4. No gameplay scripts or game files were changed.')
