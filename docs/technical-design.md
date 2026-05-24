# Technical Design

## Moduli e responsabilità
<!-- Elenca i moduli che compongono il dominio (router, service, schemas, config…) e descrivi in una riga cosa fa ciascuno. Evita sovrapposizioni: ogni responsabilità deve stare in un solo posto. -->

## Firme delle funzioni pubbliche
<!-- Riporta le signature delle funzioni/metodi che altri moduli possono chiamare: nome, parametri con tipo, tipo di ritorno. Usa la sintassi Python con type hints. Niente implementazione, solo il contratto. -->

## Orchestrazione tra moduli
<!-- Descrivi come i moduli si coordinano: chi chiama chi, in quale ordine, e quali dati passano tra loro. Un diagramma testuale (frecce ASCII) è benvenuto. -->

## Dipendenze esterne
<!-- Elenca librerie di terze parti, servizi esterni (API, DB, code) e variabili d'ambiente richieste. Per ogni dipendenza indica perché è necessaria e dove viene configurata. -->

## Edge case e gestione errori
<!-- Documenta i casi limite noti: input malformati, risorse mancanti, timeout, race condition. Per ognuno indica il comportamento atteso e l'HTTP status code restituito. -->
