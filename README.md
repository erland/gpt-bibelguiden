# Bibelguiden

Pedagogisk assistent för bibelstudier, smågrupper, självstudier, bibelstudieböcker, ledarguider, ungdoms- och familjematerial samt transformering. Dialogdriven start, högst tre följdfrågor åt gången, referens och direktlänk framför längre moderna bibelcitat, ekumeniskt balanserad standardprofil och Markdown-export.

## Aktuell arkitektur

GPT Byggaren 1.6.34, modulära Skills med gemensam kärna och en Skill (`bibelstudier`). Fem jämbördiga distributionsmål: ChatGPT Chat, OpenAI Plugin, Claude Projects, Claude Skills och OpenCode. Custom GPT är historiskt och byggs inte. Projektversion i VERSION: 1.0.0; mål 1.1.0; lokalt migrationsbygge 1.1.0-rc.3. Ingen release godkänd ännu.

- `canonical/core.md` och `canonical/skills/bibelstudier/behavior.md`: auktoritativt beteende.
- `gpt-project.yaml`: projekt-, capability-, artefakt-, state-, tool- och Skill-kontrakt.
- `knowledge/`, `templates/`, `examples/`: nio referensfiler, fem mallar, tre exempel. Åtta genererade Claude Projects-kopior finns under `knowledge/resource-projections/` (inte egna källor).
- `gpt/` och `assistant/`: ursprunglig dokumentation/instruktion för spårbarhet, inte aktiv beteendekälla.
- [Projektstatus](STATUS.md), [projektbeskrivning](PROJECT.md), [utvecklingsplan](docs/development-plan.md), [historik](docs/archive/builder-1.5/README.md).

## Bygg och kontroll

Använd Python 3.12 med `pyyaml` och `jsonschema`. Hämta [versionslåst Engine ZIP](https://github.com/erland/gpt-byggaren/releases/download/v1.6.34/gpt-byggaren-engine-1.6.34.zip), verifiera SHA-256 mot `docs/migration/engine-lock.json` och packa upp till en separat katalog (nedan `$ENGINE`). Från projektroten:

```bash
python "$ENGINE/scripts/selftest_distribution_engine.py" --source "$ENGINE"
python "$ENGINE/scripts/install_distribution_engine.py" --source "$ENGINE" --project-root .
python scripts/sync_claude_project_resources.py --check
python "$ENGINE/scripts/lint_gpt_project.py" --project-root .
python "$ENGINE/scripts/validate_generated_delivery.py" --project-root .
python scripts/build_distributions.py --project-root . --version 1.1.0-rc.3
python scripts/validate_distributions.py --project-root .
python scripts/verify_bible_runtime_resources.py 1.1.0-rc.3
python "$ENGINE/scripts/validate_generated_delivery.py" --project-root . --dist-dir dist --version 1.1.0-rc.3
```

Vid ändring av mallar/exempel: kör `python scripts/sync_claude_project_resources.py` och checka in uppdaterade kopior. `dist/` och `build/` är genererade; motorns manifest och kontrollsummor hör till leveransen.

## GitHub

CI körs på push, PR och manuell start. Den bygger med versionsnumret i VERSION för kontroll, men publicerar aldrig release. Releaseflödet startas endast manuellt via Actions → Build release distributions, med en existerande release-tag (t.ex. `v1.1.0-rc.3`). Det checkar ut exakt tagg, verifierar motor och paket och laddar upp sex ZIP-filer samt manifest och kontrollsummor till befintlig release. Stabil tagg kräver releasegodkännande i migrationsstatus och motsvarande VERSION. Taggen styr releasepaketens version. Flödet skapar inte en release/tagg och skriver inte över befintliga assets. GitHub-körning och publicerad motors kontrollsumma är ännu inte verifierade.

Strukturell verifiering är inte ett funktionellt värdtest. Se migrationsplanen för återstående MIG-06.

Regressionsplan: [evals](evals/README.md). Kör `python scripts/validate_bible_eval_plan.py` för strukturell kontroll.
