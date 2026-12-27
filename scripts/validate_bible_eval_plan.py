from pathlib import Path
import yaml
r=Path(__file__).resolve().parents[1]
files=sorted((r/'evals/model-compatibility').glob('T*.yaml'))
cases=[yaml.safe_load(f.read_text()) for f in files]
assert len(cases)==11 and len({c['id'] for c in cases})==11
assert {c['mode'] for c in cases}==set('smallgroup personal book leader youth transform dialog sources balance export safety'.split())
assert all(c['prompt'] and len(c['criteria'])>=3 for c in cases)
results=yaml.safe_load((r/'evals/results.yaml').read_text())
assert set(results['hosts'])==set('chat plugin claude-project claude-skills claude-plugin opencode'.split())
assert all(set(v)=={c['id'] for c in cases} and set(v.values())<= {'not_run','pass','fail'} for v in results['hosts'].values())
print('Regression plan: 11 scenarios, 66 host checks; schema/coverage OK; not a functional test')
