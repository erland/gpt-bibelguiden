# MIG-05 – Dokumentation och filhygien

Bas: bibelguiden-MIG-04.zip. Mål: 1.1.0, lokalt migrationsbygge 1.1.0-rc.2. VERSION kvar 1.0.0.

README, PROJECT, STATUS, PLAN och docs/development-plan.md synkroniserade. Äldre fem valideringsskript, tre kontrakt/statusfiler och tre kompatibilitets-/migrationsdokument arkiverade byte-identiskt under `docs/archive/builder-1.5/`. Inga aktiva anrop finns i nuvarande CI, projektkontrakt eller runtime-Skill; referenser i historiska inventeringsprotokoll beskriver den tidigare filstrukturen. De gamla skripten verifierar uttryckligen inaktiva runtimes, monolitisk instruktion och gammalt registry. De ersätts för aktivt strukturellt bygge av aktuell projektmodell, motorns lint/leverans-/distributionsvalidator, bytebaserad beteendemappning och runtime-resurskontroll. Funktionell regression kvar i MIG-06. Ingen historisk fil har raderats. Originalinstruktionerna och conversation starters bevaras; inga förändringar av domänmaterial eller motorkod.

Källpolicy i Knowledge är avsiktligt referensmaterial; kritiska regler finns i kanonisk kärna. Åtta genererade resursprojektioner är nödvändiga för Claude Projects; byteidentitet kontrolleras i CI. De elva kända lintvarningarna accepteras dokumenterat, inte undertryckta.

CI: push/PR/manuell, motor 1.6.34 och SHA-256 från bifogad motor. Separat workflow_dispatch för release, exakt tagg och befintlig release, stabil release gate, sex explicit namngivna ZIP-artefakter samt manifest och checksummor; ingen clobber. Versionsnumret härleds från taggen. Inga GitHub-ändringar eller faktiska GitHub-körningar i detta steg. Publicerad motors identitet mot bifogad ZIP ej verifierad.

Kontrollresultat: se mig-05-verification.log och mig-05-hygiene.json. Modellrobusthetsvalidatorns GPT Byggaren-specifika krav kvar för bedömning i MIG-06, inga värdtester utförda.
