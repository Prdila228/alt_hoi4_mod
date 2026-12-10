#!/usr/bin/env python3
"""Hide vanilla Siberian formable decisions for FER only. Copies only modified files into this mod."""
from pathlib import Path
import re,sys
mod=Path(__file__).resolve().parent
roots=[Path.home()/'Library/Application Support/Steam',Path.home()/'.local/share/Steam',Path.home()/'.steam/steam',Path('C:/Program Files (x86)/Steam')]
candidates=[]
for r in roots:
 candidates.append(r/'steamapps/common/Hearts of Iron IV')
 v=r/'steamapps/libraryfolders.vdf'
 if v.is_file():
  for x in re.findall(r'"path"\s*"([^"\n]+)"',v.read_text(errors='replace')):candidates.append(Path(x.replace('\\\\','\\'))/'steamapps/common/Hearts of Iron IV')
game=Path(sys.argv[1]).expanduser() if len(sys.argv)>1 else next((x for x in candidates if (x/'common/decisions').is_dir()),None)
if not game or not (game/'common/decisions').is_dir():sys.exit('Supply your Hearts of Iron IV installation path.')
# Parse braces while ignoring comments and quoted strings; insert conditions into matching blocks only.
lexer=re.compile(r'"(?:\\.|[^"\\])*"|#[^\n]*|[{}=]|[^\s{}=]+')
def blocks(s):
 toks=[m for m in lexer.finditer(s) if not m.group().startswith('#')]; stack=[];out=[]
 for i,m in enumerate(toks):
  if m.group()=='{':stack.append((toks[i-2].group() if i>=2 and toks[i-1].group()=='=' else '',m.end(),len(stack)))
  elif m.group()=='}' and stack:
   k,start,depth=stack.pop();out.append((k,start,m.start(),depth))
 return out
changed=0
for q in sorted((game/'common/decisions').rglob('*.txt')):
 s=q.read_text(encoding='utf-8-sig',errors='replace');bs=blocks(s);is_cat='categories' in q.parts;add=[]
 for k,a,b,d in bs:
  low=k.lower();section=s[a:b]
  if not ('siber' in low and ('form' in low or 'unif' in low or 'integrat' in low or 'ural' in low)) or d!=(0 if is_cat else 1):continue
  # For individual decisions, restrict only the Siberian formable/integration family.
  found=[(x,aa) for x,aa,bb,dd in bs if a<=aa<=b and dd==d+1 and x in ('allowed','visible')]
  if found:
   for x,aa in found:add.append((aa,' NOT = { original_tag = FER } '))
  else:add.append((a,' allowed = { NOT = { original_tag = FER } } visible = { NOT = { original_tag = FER } } '))
  print('Restricted',q.name,k)
 if add:
  dst=mod/q.relative_to(game)
  if dst.exists():print('Skipping existing mod override',dst);continue
  for a,t in sorted(set(add),reverse=True):s=s[:a]+t+s[a:]
  dst.parent.mkdir(parents=True,exist_ok=True);dst.write_text(s,encoding='utf-8-sig');changed+=1
if changed:
 q=mod/'common/decisions/categories/zzz_sp85_disable_siberia.txt'
 if q.exists():q.unlink()
 print('Updated',changed,'mod files. Vanilla unchanged.')
else:print('No exact vanilla Siberian definition found; built-in category override retained.')
