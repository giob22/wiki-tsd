---
tipo: fonte
titolo: "Signaling over bandlimited channels: OFDM"
file_raw: "consolidati/12 - ofdm_goldsmith_slides.pdf"
pagine: "1-72"
data_ingest: 2026-11-27
formato: slide-pdf
argomenti: ["trasmissione multiportante", "FDM", "OFDM", "ortogonalità delle sottoportanti", "ISI e ICI", "banco di correlatori", "PSD dell'OFDM", "prefisso ciclico", "convoluzione circolare", "IFFT e FFT", "equalizzazione a una presa", "codifica e interleaving", "IEEE 802.11a", "modulazione adattativa", "PAPR", "offset di frequenza e di tempo", "scelta del numero di sottoportanti"]
---

# Signaling over bandlimited channels: OFDM (Lezione 15)

## Sommario · [[12 - ofdm_goldsmith_slides.pdf#page=1|p. 1]]–[[12 - ofdm_goldsmith_slides.pdf#page=72|p. 72]]

Il consolidato raccoglie 44 slide e gli appunti intercalati. La numerazione ufficiale termina a 44/45. Il prefisso protegge la finestra FFT e permette di equalizzare ciascun tono separatamente.

## Punti chiave · [[12 - ofdm_goldsmith_slides.pdf#page=2|p. 2]]–[[12 - ofdm_goldsmith_slides.pdf#page=72|p. 72]]

1. Simbolo lungo ⇒ poca memoria del canale (slide 2); ogni ramo FDM è una modulazione lineare (slide 4); le bande di guardia sprecano banda (slide 5).
2. Figura dei cicli: in $[0,T_u)$ la sottoportante $i$ compie esattamente $i$ cicli (slide 8).
3. Appunti sulla distinzione ISI/ICI: ISI tra blocchi detta **IBI**; nella FDM bastava l'ortogonalità temporale, nell'OFDM serve la biortogonalità.
4. Appunti sul ricevitore: errore di sincronizzazione in tempo ⇒ ISI, in frequenza ⇒ ICI.
5. Rumore: gaussiano circolarmente simmetrico ⇒ ogni sottoportante è un canale AWGN indipendente (slide 13); appunti su $N_0$ in banda base e calcolo completo della correlazione (p. 13–14).
6. PSD ricavata dal richiamo $(E_s/T)\lvert P(f)\rvert^2$ con simboli indipendenti tra sottoportanti; banda $\approx N/T_u$ (slide 14, appunti di p. 15–16).
7. Esempio di banda senza margine: $B_{FDM}=N(1+\alpha)/T_u=1.28$ MHz, $B_{overlap}\simeq0.645$ MHz (slide 15).
8. Il canale dispersivo dà ISI **e ICI**: le sottoportanti ritardate non sono sinusoidi complete (slide 16, con appunti).
9. Segnale col CP scritto con impulsi $\psi_i(t)$ lunghi $T$ (slide 18).
10. Con la DFT unitaria $W_n[k]$ resta bianco (slide 29).
11. MMSE: ZF ad alto SNR, niente amplificazione del rumore a basso SNR; $H[k]$ stimato con i piloti (slide 32).
12. Interleaving spiegato per parole di codice (slide 33).
13. **Esempio di CP con numeri nuovi**: $L_{cp}=5$, $T=133\ \mu$s, $\eta_{cp}\approx96.2\%$, $R_b\approx3.85$ Mbit/s, il CP costa meno del 4% (slide 37).
14. 802.11a: CP adatto agli ambienti indoor; piloti e toni vuoti; 54 Mbit/s con 64-QAM e codice 3/4 (slide 38–39).
15. Modulazione adattativa su un canale a due prese $h=[1,0.8]$, $N=16$, con soglie di SNR (slide 40).
16. PAPR nel caso peggiore: 12 dB per $N=16$, 18 dB per $N=64$ (slide 42).
17. Offset di frequenza in forma chiusa $e^{j\pi(k-i+\epsilon_f)}\text{sinc}(k-i+\epsilon_f)$, termine utile ridotto di $\text{sinc}(\epsilon_f)$; offset di tempo innocuo solo nella parte del CP non toccata dal blocco precedente (slide 43).

## Concetti introdotti

- [[ofdm]]
- [[prefisso-ciclico]]
- [[ofdm-con-fft]]
- [[equalizzazione-ofdm]]
- [[limiti-dell-ofdm]]
- entità: [[ieee-802-11a]], [[fft]]
- esercizi: [[dimensionamento-ofdm]]

## Domande aperte · [[12 - ofdm_goldsmith_slides.pdf#page=27|p. 27]]–[[12 - ofdm_goldsmith_slides.pdf#page=29|p. 29]], [[12 - ofdm_goldsmith_slides.pdf#page=58|p. 58]], [[12 - ofdm_goldsmith_slides.pdf#page=71|p. 71]]

- Il PDF non tratta come si stimano in pratica $H[k]$, l'offset di frequenza e il timing in un sistema OFDM (solo l'accenno ai piloti della slide 32 e il rinvio alla stima di canale della slide 39). La nuova versione aggiunge solo che $H[k]$ si stima con simboli pilota noti (slide 32), senza dire come.
- Nella nuova versione la slide 11 ha l'annotazione «da vedere» sul $-1$ di $\frac{e^{j2\pi\nu T_u}-1}{j2\pi\nu T_u}$: il passaggio è espanso in [[ofdm]] (derivazione della condizione sinc).

## Domande da esame

- Perché un sistema multiportante combatte l'ISI? Che differenza c'è tra FDM e OFDM?
- Scrivi gli impulsi OFDM e dimostra che sono ortonormali. Perché la spaziatura minima è $1/T_u$?
- Che cosa sono ISI e ICI nella statistica di decisione di un sistema multiportante? Quando si annullano?
- Ricava la statistica del rumore all'uscita dei correlatori OFDM.
- Ricava la PSD di un segnale OFDM. Quale ipotesi permette di sommare le PSD delle sottoportanti?
- Che cos'è il prefisso ciclico? Perché una guardia vuota non basta? Qual è la condizione sulla sua durata?
- Dimostra che con il CP l'uscita del correlatore $i$ è $H(i/T_u)a_i[n]+w_i[n]$.
- Come si realizza l'OFDM con IFFT/FFT? Disegna trasmettitore e ricevitore in banda base.
- Perché il CP trasforma la convoluzione lineare in circolare? Ricava $Y_n[k]=H[k]a_k[n]+W_n[k]$.
- Equalizzazione a una presa: ZF e MMSE. Che succede su un nullo spettrale?
- Quanto costa il CP? Calcola efficienza e bit rate di un sistema dato (esempio 802.11a).
- Che cos'è il PAPR e perché è un problema? Qual è il caso peggiore?
- Perché l'OFDM è sensibile agli offset di frequenza? Che effetto ha un errore di timing dentro il CP?
- Come si sceglie il numero di sottoportanti?

_Aggiornato: 2026-12-23 — Allineamento ai consolidati della seconda intercorso. Storico: 2026-12-01 — terza versione (new2): identica alla nuova senza appunti; 2026-11-30 — sezione sulla nuova versione delle slide (ofdm_goldsmith_slides(new).pdf); 2026-11-27 — creazione (ingest di ofdm_goldsmith_slides.pdf, Lezione 15)_
