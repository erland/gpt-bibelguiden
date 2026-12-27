# GPT Byggaren 1.7.1 – migrationsverifiering

Projekt: Bibelguiden 1.3.0, GitHub main 86f4a913dc5dcea24e6f6b17ae003137432d6eb6. Senaste tidigare publicerade tagg v1.2.1, samma commit. Den gamla VERSION 1.0.0 korrigerades till nästa minor-version 1.3.0. Ingen tagg eller release publiceras här.

## Beslut och spårbarhet

- Säker kopieringsmigrering med originalmotorn (selftest i engine-selftest-1.7.1.json). Projektet hade redan en modulär kärna med en sammanhållen skill, så inte uppdelat på nytt. Originalinstruktioner, canonical, knowledge, exempel och domänmallar bevarade byte-identiskt.
- Runtime target contract 2 och Claude Plugin tillagd som sjätte distributionsmål. Plugin-ID bibelguiden; ett skill-anrop, /bibelguiden:bibelstudier. Ingen start-skill eftersom en enda skill redan är entydig.
- Engine-kandidater granskade: byggmotor, projektmodell, resursprojektion, validering och historiska kontroller. Ingen körbar domänfunktion deklarerad, ingen projektspecifik Engine ZIP. Valideringsskript och historik bevarade; utökade domänkontroller till sex mål.
- Engine-version och publicerad SHA-256 från GitHub release v1.7.1; installerad motor 1.7.1 klarade originalets självtest. Release-arkivet i sig hämtades inte; GitHub CI kontrollerar arkivets digest före installation. Se engine-lock.json.
- CI och release använder versionspinning och kräver sex runtime-mål. Release laddar upp sju ZIP + manifest och checksummor; inga extra runtime-mål.

## Resultat, lokalt

| Kontroll | Resultat |
|---|---|
| Originalmotorns integritet, installation, smoke-build | PASS |
| Claude Projects resursprojektion | PASS |
| Regressionstestplan: 11 scenarier × 6 värdar | PASS (planstruktur, inte exekvering) |
| Kanonisk lint på ren källkatalog | 0 fel, 11 icke-blockerande varningar |
| Hygiene final | PASS, inga fynd |
| Validering av källkontrakt med sex mål | PASS |
| Bygg/validering av sex runtime-ZIP och projekt-ZIP | PASS |
| Domänkontroll per runtime | 18/18 beteendeblock, 17/17 resurser byte-identiska |
| SHA-256 för samtliga sju arkiv | PASS |
| Kanonisk model robustness-validator | Ej tillämplig som domäntest: MODEL-ROBUSTNESS-001 kräver explicit_state_machine; Bibelguiden är guided utan obligatoriskt persistent state. Inte PASS. |
| Funktionell värdregression | Inte körd; 66 kontroller kvar |
| GitHub CI/release | Återstår för nya committen; ingen release publicerad |

Lintvarningarna avser 10 avsiktliga dubbletter (historiska källor och synkroniserade Claude Projects-projektioner) samt knowledge/source-policy.md (referensmaterial; normativ policy ligger i core). Inga domänresurser har tagits bort. Strukturparitet är inte likvärdig med funktionell värdparitet.

Nästa åtgärd: verifiera CI på PR och kör värdregression enligt evals/README.md före separat releasebeslut.
