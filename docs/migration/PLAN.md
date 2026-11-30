# Migration till GPT Byggaren 1.6.34

Bas: b90ae9cafddb305d9afeefc9c95a91ff2fb47fd4 (bifogad ZIP), Bibelguiden 1.0.0. Föreslagen release 1.1.0. GitHub-arbetsflöde.

## MIG-01: inventering
Genomförd. Se discovery.json, runtime-assessment.json och engine-selftest.json. Originalinstruktionerna är byte-identiska. 9 knowledge, 5 mallar, 3 exempel. Sju scripts är bygg- och kontrollskript, inte domänverktyg. Legacy custom GPT är historisk; tidigare inaktiva mål saknar regressionstest. Inga källfiler har ändrats.

## Målarkitektur (godkänd i MIG-02)
Modular skills med en sammanhållen skill `bibelstudier` och gemensam core. Alla sex lägen är varianter av samma pedagogiska flöde, inte oberoende ansvarsområden. Core: identitet, dialog, källpolicy, teologisk balans, säkerhet och exportprinciper. Skill: studieformer, metadata, nivå, profiler, översättning, parallelltexter, strukturer och transformering. Bevara original och mappa samtliga avsnitt. Explicit resurslista: nio knowledge-filer och fem mallar; bedöm tre exempel som referenser. Inga runtime-scripts. Guided profil, inget obligatoriskt persistent state, valfri Markdown-artefakt, webb där tillgängligt, inga egna MCP-verktyg. Fem peer runtimes: chat, plugin, claude_project, claude_skills, opencode. Verifiera faktisk värdkompatibilitet separat.

## MIG-02: projektmodell
Genomförd – se MIG-02.md.
Skapa nytt kontrakt och canonical core/skill; bevara beteenden, spårbarhet och resurser. Validera modell och resurslistor.

## MIG-03: motor
Genomförd – se MIG-03.md.
Installera originalmotor 1.6.34, verifiera installerade filer, versionslås CI.

## MIG-04: fem distributioner
Genomförd – se MIG-04.md.
Bygg och validera med originalmotor, kontrollera projektioner och resursparitet.

## MIG-05: dokumentation och filhygien
Genomförd – se MIG-05.md. Dokumentation synkroniserad, historiska kontrakt och valideringar arkiverade, separat manuellt releaseflöde infört. Lokalt RC-bygge och kontroller genomförda; GitHub-exekvering återstår.

## MIG-06: slutverifiering
Lint, hygiene, bygg/validering, regressionsfall för sex lägen, dialog, källor, balans och export. Skilj strukturella test från funktionella värdtester. Leverera ZIP och fem distributioner, bedöm release.

MIG-06: lokal verifiering och testplan i MIG-06.md; funktionell regression och GitHub-verifiering återstår.
