# Bibelguiden – projektmodell

Version 1.0.0, mål 1.1.0. Motor GPT Byggaren 1.6.34. GitHub-arbetsflöde.

## Arkitektur

Gemensam kärna och sammanhållen Skill `bibelstudier` med explicit resurskontrakt. Guided modellprofil; inget obligatoriskt persistent state, egna MCP-verktyg eller runtime-skript. Webbåtkomst och Markdown-artefakter vid behov. Alla sex arbetslägen delar källpolicy, dialog och teologisk balans. Fem aktiva peer-distributioner härleds från `gpt-project.yaml`; Custom GPT byggs inte.

## Källor och spårbarhet

Kanoniska instruktioner: `canonical/`. 17 domänresurser: 9 Knowledge, 5 mallar, 3 exempel. Åtta genererade projektioner för Claude Projects har en synkroniseringskontroll. Originalinstruktion och avsnittsmappning bevaras. Historiska 1.5-kontrakt och valideringar har arkiverats utan att raderas. Originalmotorn är oförändrad.

[Utvecklingsplan](docs/development-plan.md) · [Migrationsplan](docs/migration/PLAN.md) · [Status](STATUS.md) · [Hygienrapport](docs/migration/MIG-05.md)
