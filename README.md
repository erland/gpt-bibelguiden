# Bibelguiden

Pedagogisk assistent för bibelstudier, smågrupper, självstudier, bibelstudieböcker, ledarguider, ungdoms- och familjematerial samt transformering. Dialogdriven start, högst tre följdfrågor åt gången, referens och direktlänk framför längre moderna bibelcitat, ekumeniskt balanserad standardprofil och Markdown-export.

## Aktuell arkitektur

GPT Byggaren 1.7.1, modulära Skills med gemensam kärna och en Skill (`bibelstudier`). Sex jämbördiga distributionsmål: ChatGPT Chat, OpenAI Plugin, Claude Projects, Claude Skills, Claude Plugin och OpenCode. Custom GPT är historiskt och byggs inte. Nästa projektversion i VERSION: 1.3.0 (senaste publicerade tagg v1.2.1). Detta är en verifierad lokal byggkandidat, inte en publicerad release.

- `canonical/core.md` och `canonical/skills/bibelstudier/behavior.md`: auktoritativt beteende.
- `gpt-project.yaml`: projekt-, capability-, artefakt-, state-, tool- och Skill-kontrakt.
- `knowledge/`, `templates/`, `examples/`: nio referensfiler, fem mallar, tre exempel. Åtta genererade Claude Projects-kopior finns under `knowledge/resource-projections/` (inte egna källor).
- `gpt/` och `assistant/`: ursprunglig dokumentation/instruktion för spårbarhet, inte aktiv beteendekälla.
- [Projektstatus](STATUS.md), [projektbeskrivning](PROJECT.md), [utvecklingsplan](docs/development-plan.md), [historik](docs/archive/builder-1.5/README.md).

## Bygg och kontroll

Använd Python 3.12 med `pyyaml` och `jsonschema`. Hämta [versionslåst Engine ZIP](https://github.com/erland/gpt-byggaren/releases/download/v1.7.1/gpt-byggaren-engine-1.7.1.zip), verifiera SHA-256 mot `docs/migration/engine-lock.json` och packa upp till en separat katalog (nedan `$ENGINE`). Från projektroten:

```bash
python "$ENGINE/scripts/selftest_distribution_engine.py" --source "$ENGINE"
python "$ENGINE/scripts/install_distribution_engine.py" --source "$ENGINE" --project-root . --require-current-targets
python scripts/sync_claude_project_resources.py --check
python "$ENGINE/scripts/lint_gpt_project.py" --project-root .
python "$ENGINE/scripts/validate_generated_delivery.py" --project-root . --require-current-targets
python scripts/build_distributions.py --project-root . --version 1.3.0
python scripts/validate_distributions.py --project-root .
python scripts/verify_bible_runtime_resources.py 1.3.0
python "$ENGINE/scripts/validate_generated_delivery.py" --project-root . --require-current-targets --dist-dir dist --version 1.3.0
```

Vid ändring av mallar/exempel: kör `python scripts/sync_claude_project_resources.py` och checka in uppdaterade kopior. `dist/` och `build/` är genererade; motorns manifest och kontrollsummor hör till leveransen.

## GitHub

CI körs på push, PR och manuell start. Den bygger med versionsnumret i VERSION för kontroll, men publicerar aldrig release. Releaseflödet startas vid publicering av en GitHub Release eller manuellt via Actions → Build release distributions, med en existerande release-tag (t.ex. `v1.3.0`). Det checkar ut exakt tagg, verifierar motor och paket och laddar upp sju ZIP-filer samt manifest och kontrollsummor till befintlig release. Funktionell releaseberedskap bedöms separat i migrationsstatus; workflow validerar tagg och artefakter. Taggen styr releasepaketens version. Flödet skapar inte en release/tagg och skriver inte över befintliga assets. Publicerad motors SHA-256 är hämtad från GitHubs release-metadata. CI verifierar själva arkivbytes mot kontrollsumman; GitHub-körning för denna migration återstår.

Strukturell verifiering är inte ett funktionellt värdtest. Se migrationsplanen för återstående MIG-06.

Regressionsplan: [evals](evals/README.md). Kör `python scripts/validate_bible_eval_plan.py` för strukturell kontroll.

## Claude Plugin
Installera Claude Plugin-ZIP där värden stöder egna plugins. Anropa `/bibelguiden:bibelstudier`. En start-skill behövs inte eftersom det finns en enda domänskill. Ingen projektspecifik Engine ZIP behövs: alla Python-skript är bygg- och kontrollverktyg, inte runtimeverktyg.
