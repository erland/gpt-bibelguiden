# Bibelguiden – projektmodell

Version 1.3.0 (byggkandidat, tidigare publicerad tagg v1.2.1). Motor GPT Byggaren 1.7.1. GitHub-arbetsflöde.

## Arkitektur

Gemensam kärna och sammanhållen Skill `bibelstudier` med explicit resurskontrakt. Guided modellprofil; inget obligatoriskt persistent state, egna MCP-verktyg eller runtime-skript. Webbåtkomst och Markdown-artefakter vid behov. Alla sex arbetslägen delar källpolicy, dialog och teologisk balans. Sex aktiva peer-distributioner härleds från `gpt-project.yaml`; Custom GPT byggs inte.

## Källor och spårbarhet

Kanoniska instruktioner: `canonical/`. 17 domänresurser: 9 Knowledge, 5 mallar, 3 exempel. Åtta genererade projektioner för Claude Projects har en synkroniseringskontroll. Originalinstruktion och avsnittsmappning bevaras. Historiska 1.5-kontrakt och valideringar har arkiverats utan att raderas. Originalmotorn 1.7.1 är installerad oförändrad. Claude Plugin tillkommer, namnet är bibelguiden utan gpt-prefix. Ingen projektspecifik Engine behövs.

[Utvecklingsplan](docs/development-plan.md) · [Migrationsplan](docs/migration/PLAN.md) · [Status](STATUS.md) · [Hygienrapport](docs/migration/MIG-05.md)
