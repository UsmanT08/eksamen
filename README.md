1. Introduksjon

Under eksamen har jeg utviklet en funksjonell nettside for bilutleie. Løsningen kombinerer HTML, CSS, Python og MariaDB for å skape en fullstack webapplikasjon der brukere kan se, registrere og bestille biler.

Målet med prosjektet var å vise forståelse for både frontend og backend, samt hvordan en database kan brukes til å lagre og hente data dynamisk.

2. Teknologier brukt
HTML

HTML ble brukt til å strukturere nettsiden. Jeg laget sider som blant annet:

Forside
Biloversikt
Bestillingsside
Kontaktinformasjon

HTML-elementer ble brukt til å vise biler, beskrivelser og skjemaer for bestilling.

CSS

CSS ble brukt til å gjøre nettsiden brukervennlig og visuelt pen. Jeg har blant annet:

Laget layout med flexbox/grid
Designet knapper og skjemaer
Sørget for responsivt design slik at siden fungerer på mobil og PC
Brukt farger og spacing for et rent uttrykk
Python (Backend)

Python ble brukt som backend-løsning for å håndtere logikk og kobling til databasen.

Funksjoner i backend:

Hente bilinformasjon fra databasen
Registrere nye bestillinger
Validere data fra skjema
Behandle forespørsler fra nettsiden

Backend sørger for at nettsiden er dynamisk og ikke bare statisk HTML.

MariaDB (Database)

MariaDB ble brukt som database for å lagre informasjon.

Databasen inneholder blant annet:

Biler (modell, merke, pris, tilgjengelighet)
Kunder
Bestillinger

Jeg brukte SQL-spørringer for å:

Hente ut bildata til nettsiden
Lagre bestillinger fra brukere
Oppdatere tilgjengelighet på biler
3. Funksjonalitet

Nettsiden har følgende funksjoner:

Viser tilgjengelige biler fra database
Brukere kan se detaljer om hver bil
Bestillingsskjema for å leie bil
Data lagres i MariaDB
Backend oppdaterer database automatisk ved bestilling
4. Databaseoppsett (kort forklart)

Eksempel på tabeller:

Biler

id
merke
modell
pris_per_dag
tilgjengelig

Kunder

id
navn
telefon
epost

Bestillinger

id
bil_id
kunde_id
startdato
sluttdato
5. Hvordan systemet fungerer
Brukeren åpner nettsiden (HTML/CSS)
Python henter bilinformasjon fra MariaDB
Data vises dynamisk på nettsiden
Bruker fyller ut bestillingsskjema
Python sender data til MariaDB
Bestillingen lagres og bilen markeres som utilgjengelig
6. Konklusjon

Prosjektet viser hvordan man kan bygge en fullstack webapplikasjon med HTML, CSS, Python og MariaDB. Jeg har lært hvordan frontend og backend samarbeider, samt hvordan en database brukes til å lagre og hente informasjon dynamisk.
