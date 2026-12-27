# Migration till GPT Byggaren 1.7.1

Bas: GitHub main, commit 86f4a913dc5dcea24e6f6b17ae003137432d6eb6. Senaste publicerade tagg v1.2.1 pekar på samma commit; tidigare VERSION 1.0.0 var inaktuell. Nästa projektversion 1.3.0. GitHub-arbetsflöde. [Tidigare plan för 1.6.34](PLAN-1.6.34.md) bevaras som historik.

- [x] MIG-01 Inventering: befintlig modulär core + en domänskill, nio kunskapsfiler, fem mallar, tre exempel, inga runtime-skript.
- [x] MIG-02 Projektmodell: runtime target contract 2, sex jämbördiga runtimepaket, Claude Plugin tillagd; explicit resurskontrakt och domäninstruktioner oförändrade.
- [x] MIG-03 Motor: originalmotor 1.7.1 installerad efter godkänt självtest; CI versionslåst till publicerad arkivdigest.
- [x] MIG-04 Distributioner: sex runtime-ZIP och en projekt-ZIP; strukturell kontroll av beteende och resurser.
- [x] MIG-05 Dokumentation och filhygien: uppdaterade aktiva statusfiler, bevarad historik och projektspecifika valideringar, CI/release inkluderar Claude Plugin.
- [ ] MIG-06 Slutverifiering: lokal lint, bygg, distributioner, checksumma och domänstruktur verifierade; funktionell värdregression och GitHub CI återstår. Se [verifieringsrapport](upgrade-1.7.1.md) och [regressionsplan](../../evals/README.md).

Ingen projektspecifik Engine ZIP eller extra start-skill behövs. Ingen ny release godkänns enbart på paketeringsresultat.
