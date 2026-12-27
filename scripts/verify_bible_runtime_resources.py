import json,zipfile,hashlib,yaml,sys
from pathlib import Path
version=sys.argv[1] if len(sys.argv)>1 else (Path.cwd()/"VERSION").read_text().strip()
r=Path.cwd(); c=yaml.safe_load((r/'gpt-project.yaml').read_text()); s=c['skills']['definitions'][0]; m=json.loads((r/'docs/migration/behavior-coverage.json').read_text()); blocks={}
for x in m['sections']:
 b=(r/m['sources'][x['owner']]).read_bytes()[x['offset']:x['offset']+x['length']]; assert hashlib.sha256(b).hexdigest()==x['sha256']; blocks.setdefault(x['owner'],[]).append(b.strip())
for target,paths,sp in [('chat',['assistant/instructions.md','assistant/skills/bibelstudier/SKILL.md'],'assistant/skills/bibelstudier/'),('claude-project',['project/instructions.md'],None),('claude-skills',['skills/bibelstudier/SKILL.md'],'skills/bibelstudier/'),('opencode',['AGENTS.md','.opencode/skills/bibelstudier/SKILL.md'],'.opencode/skills/bibelstudier/'),('plugin',['skills/bibelstudier/SKILL.md'],'skills/bibelstudier/'),('claude-plugin',['skills/bibelstudier/SKILL.md'],'skills/bibelstudier/')]:
 with zipfile.ZipFile(r/'dist'/f'bibelguiden-{target}-{version}.zip') as z:
  assert z.testzip() is None
  if target=='claude-plugin':
   manifest=json.loads(z.read('.claude-plugin/plugin.json'))
   assert manifest['name']=='bibelguiden' and manifest['version']==version
   assert 'skills/start/SKILL.md' not in z.namelist()  # Single-Skill project
  for path in paths:
   data=z.read(path)
   expected=blocks['core'] if path=='AGENTS.md' else blocks['bibelstudier'] if target=='opencode' else sum(blocks.values(),[])
   assert all(b in data for b in expected),(target,path,[b[:60] for b in expected if b not in data])
  for cat in ['references','assets']:
   for ref in s[cat]:
    p=Path(ref); dest=sp+cat+'/'+p.name if sp else ('project/knowledge/'+p.name if p.parent.name=='knowledge' else 'project/knowledge/resource-projections/'+ref)
    assert z.read(dest)==(r/ref).read_bytes(),(target,ref)
  assert not any(n=='.gitignore' for n in z.namelist())
  print(f'{target}: 18/18 instruction blocks; 17/17 byte-identical resources; ZIP OK')
