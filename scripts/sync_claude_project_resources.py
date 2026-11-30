"""Generate/check Claude Projects knowledge projections from explicit Skill resources."""
from pathlib import Path
import argparse
import yaml
root = Path(__file__).resolve().parents[1]
p = argparse.ArgumentParser(); p.add_argument('--check', action='store_true'); args = p.parse_args()
cfg = yaml.safe_load((root/'gpt-project.yaml').read_text())
for skill in cfg['skills']['definitions']:
    for ref in skill['references'] + skill['assets']:
        src = root/ref
        if src.parent == root/'knowledge': continue
        dst = root/'knowledge'/'resource-projections'/ref
        if args.check:
            if not dst.is_file() or dst.read_bytes() != src.read_bytes(): raise SystemExit(f'Stale projection: {dst}')
        else:
            dst.parent.mkdir(parents=True, exist_ok=True); dst.write_bytes(src.read_bytes())
print('Claude Projects resource projections: OK')
