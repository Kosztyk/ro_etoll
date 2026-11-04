# RO eToll — Întrebări frecvente

## Pot instala integrarea înainte de aprobarea HACS?

Da. Adaugă `https://github.com/Kosztyk/ro_etoll` ca depozit personalizat
HACS (tip **Integration**) sau copiază folderul `custom_components/ro_etoll`
în configurația Home Assistant și repornește instanța.

## Pot folosi ROeID sau MFA interactiv?

Nu. Integrarea acceptă în prezent numai autentificarea eToll prin nume de
utilizator/e-mail și parolă, dacă portalul permite autentificarea directă.

## De ce nu apar vehiculele?

Verifică dacă profilul curent este selectat în portal și dacă vehiculele
sunt înregistrate acolo. Numărătoarea se referă la vehicule de tip CAR.

## Este „Notificări eToll” numărul mesajelor necitite?

Nu este confirmat. Senzorul expune numărul întors de API-ul sumarului, fără
să îl interpreteze ca număr de mesaje necitite.

## De ce nu afișează un senzor de peaje cifra zero?

`UNAVAILABLE` indică date indisponibile, nu absența trecerilor. Integrarea
nu transformă rezultatele necunoscute în zero și nu poate deduce restanțe.

## Cum primesc o alertă la expirarea rovinietei?

Folosește senzorul binar **Rovinietă expiră curând** (prag configurabil) sau
adaptează [exemplul de automatizare](examples/automation_rovinieta.yaml).
Înlocuiește ID-ul entității cu cel din instalarea ta.

## Ce reprezintă „Date învechite”?

Un senzor binar de diagnostic pentru fiecare sursă; se activează când nu
există încă o actualizare reușită sau ultima actualizare depășește pragul
configurat (implicit 2 ore).

## Pot păstra entitățile după actualizare?

Da, dacă rămâi pe domeniul `ro_etoll` și înlocuiești folderul componentei.
La trecerea de la domeniul vechi `erovinieta` trebuie adăugată o integrare
nouă și ajustate ID-urile entităților în automatizări și panouri.
