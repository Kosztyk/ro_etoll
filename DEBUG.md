# RO eToll — Ghid de depanare

## 1. Verifică instalarea

Confirmă că fișierul `/config/custom_components/ro_etoll/manifest.json`
există, că subfolderele `translations/` și `brand/` sunt prezente, apoi
repornește Home Assistant. Verifică versiunea în manifest.

## 2. Verifică autentificarea

Autentifică-te în [portalul eToll](https://portal.etoll.ro/portal-extern/)
cu aceeași adresă de e-mail/parolă. Verifică profilul curent și vehiculele.
Autentificarea exclusiv prin ROeID sau MFA interactiv nu este acceptată.

## 3. Identifică sursa indisponibilă

În Home Assistant, deschide **Instrumente pentru dezvoltatori → Stări** și
consultă senzorii **Ultima actualizare reușită (sursă)**, **Date învechite
(sursă)** și, pentru peaje, **Stare verificare peaje**. `UNAVAILABLE` nu
înseamnă zero. Datele de expirare pot fi disponibile și din eligibilitatea
vehiculului; aceasta nu dovedește singură că rovinieta este activă.

## 4. Activează temporar jurnalizarea

Adaugă în `configuration.yaml`:

```yaml
logger:
  default: warning
  logs:
    custom_components.ro_etoll: debug
```

Repornește Home Assistant sau reîncarcă setările logger, reproduce eroarea
și verifică **Setări → Sistem → Jurnale**. Dezactivează nivelul `debug`
după diagnosticare.

## 5. Exportă diagnosticele cu atenție

Din **Setări → Dispozitive și servicii → RO eToll**, descarcă diagnosticele.
Integrarea încearcă să elimine identificatorii sensibili, dar verifică
manual înainte de partajare. Nu publica parole, tokenuri, VIN, numere de
înmatriculare, adrese e-mail ori capturi HAR brute.

## 6. Raportează problema

Deschide un tichet la
[GitHub Issues](https://github.com/Kosztyk/ro_etoll/issues) cu versiunea
Home Assistant, versiunea integrării, tipul erorii, pași de reproducere și
fragmente de jurnal redactate.
