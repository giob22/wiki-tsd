---
tipo: fonte
titolo: "Channel coding"
file_raw: "consolidati/13 - Codifica_canale.pdf"
pagine: "1-62"
data_ingest: 2026-12-23
formato: slide-pdf
argomenti: [LBC, FEC, Viterbi, interleaving]
---
# Codifica di canale

## Sommario · [[13 - Codifica_canale.pdf#page=1|p. 1]]–[[13 - Codifica_canale.pdf#page=62|p. 62]]

Il codificatore introduce vincoli verificabili. Nei blocchi si cercano parole compatibili con le parità, nel trellis cammini compatibili con la memoria. L'interleaver cambia la distribuzione degli errori che il decodificatore deve affrontare.

## Punti chiave · [[13 - Codifica_canale.pdf#page=2|p. 2]]–[[13 - Codifica_canale.pdf#page=62|p. 62]]

1. Ridondanza, distanza e matrici di controllo.
2. Sindrome, codici ciclici, decisioni hard e soft.
3. Prestazioni in AWGN, codici binari e Reed–Solomon.
4. Registro, trellis, Viterbi e diversità temporale.

## Concetti introdotti

[[codici-a-blocchi]], [[decodifica-di-sequenza]], [[esempi-codifica-canale]].

## Domande aperte · [[13 - Codifica_canale.pdf#page=32|p. 32]]

La nota a mano invita a non approfondire le approssimazioni. Le stime sono riportate per leggere il confronto, senza dedurne una BER esatta.

### Complessità del decodificatore · [[13 - Codifica_canale.pdf#page=58|p. 58]]

La nota «No/Sì» non specifica se la complessità sia richiesta all’esame. La derivazione è disponibile in [[decodifica-di-sequenza]].

## Domande da esame

- Perché una sindrome nulla può nascondere un errore?
- Come cambiano distanza minima e capacità correttiva aggiungendo la parità a Hamming?
- Quale informazione perde la decisione hard?
- Perché si possono scartare i percorsi perdenti nello stesso stato?
- Come si sceglie la profondità di interleaving?

_Aggiornato: 2026-12-23 — Codifica di canale_
