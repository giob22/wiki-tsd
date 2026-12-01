---
tipo: fonte
titolo: "Signaling over bandlimited channels: OFDM"
file_raw: "ofdm_goldsmith_slides.pdf"  # 53 slide con appunti a lezione, più 5 pagine di soli appunti (p. 4, 9, 10, 13, 14): 58 pagine
pagine: "1-58"
data_ingest: 2026-11-27
formato: slide-pdf
argomenti: ["trasmissione multiportante", "FDM", "OFDM", "ortogonalità delle sottoportanti", "ISI e ICI", "banco di correlatori", "PSD dell'OFDM", "prefisso ciclico", "convoluzione circolare", "IFFT e FFT", "equalizzazione a una presa", "codifica e interleaving", "IEEE 802.11a", "modulazione adattativa", "PAPR", "offset di frequenza e di tempo", "scelta del numero di sottoportanti"]
---

# Signaling over bandlimited channels: OFDM (Lezione 15)

## Sommario · [[ofdm_goldsmith_slides.pdf#page=1|p. 1]]–[[ofdm_goldsmith_slides.pdf#page=58|58]]

Lezione del 27/11, slide della prof. Darsena (a.a. 2026-27) basate su Goldsmith, cap. 12. Il PDF ha 53 slide e 5 pagine di soli appunti a mano: p. 4 (conversione serie/parallelo come decomposizione polifase), p. 9 (schema con i mapper, $T_u=NT_b$, perché rallentare il sistema aiuta contro l'ISI), p. 10 (canale piatto su ogni sottoportante), p. 13 (ISI e ICI, due ortogonalità), p. 14 (calcolo dell'ortogonalità e perché la FFT ha reso pratico l'OFDM). Corrispondenza: slide 1–3 = p. 1–3, slide 4–7 = p. 5–8, slide 8–9 = p. 11–12, slide 10–53 = p. 15–58.

È la terza risposta all'ISI della Lezione 14, dopo equalizzatori e MLSE. Il flusso di bit si divide in $N$ flussi lenti, ciascuno su una sottoportante: su ogni sottoportante il canale sembra piatto. Nella FDM le bande sono separate da guardie; nell'OFDM si sovrappongono ma restano ortogonali perché gli impulsi sono esponenziali troncati su $T_u$ con spaziatura $\Delta f=1/T_u$, la minima per cui la sinc del prodotto scalare si annulla. In ricezione un banco di correlatori dà $r_i[n]=a_i[n]+w_i[n]$, senza ISI né ICI, con rumore i.i.d.; la PSD è una somma di sinc². Su un canale dispersivo il prefisso ciclico, una copia della coda del blocco lunga almeno quanto la memoria del canale, isola i blocchi e trasforma la convoluzione in circolare: dopo la FFT ogni sottoportante vede un solo coefficiente, $Y_n[k]=H[k]a_k[n]+W_n[k]$, e si equalizza con una divisione (ZF) o con l'MMSE a una presa. Campionando a $T_u/N$ il modulatore diventa una IFFT e il demodulatore una FFT. Il CP costa $L_{cp}/(N+L_{cp})$ di tempo ed energia; i nulli spettrali non si recuperano e si combattono con codifica, interleaving e modulazione adattativa. I limiti dell'OFDM sono il PAPR elevato e la sensibilità agli offset di frequenza (ICI) e di tempo; la scelta di $N$ bilancia overhead, sensibilità all'offset e PAPR. Esempi numerici: Goldsmith 12.2–12.4 e IEEE 802.11a.

## Punti chiave · [[ofdm_goldsmith_slides.pdf#page=2|p. 2]], [[ofdm_goldsmith_slides.pdf#page=7|7]], [[ofdm_goldsmith_slides.pdf#page=11|11]], [[ofdm_goldsmith_slides.pdf#page=12|12]], [[ofdm_goldsmith_slides.pdf#page=16|16]], [[ofdm_goldsmith_slides.pdf#page=18|18]], [[ofdm_goldsmith_slides.pdf#page=21|21]], [[ofdm_goldsmith_slides.pdf#page=24|24]], [[ofdm_goldsmith_slides.pdf#page=26|26]], [[ofdm_goldsmith_slides.pdf#page=30|30]], [[ofdm_goldsmith_slides.pdf#page=33|33]], [[ofdm_goldsmith_slides.pdf#page=38|38]], [[ofdm_goldsmith_slides.pdf#page=40|40]], [[ofdm_goldsmith_slides.pdf#page=43|43]], [[ofdm_goldsmith_slides.pdf#page=44|44]], [[ofdm_goldsmith_slides.pdf#page=48|48]], [[ofdm_goldsmith_slides.pdf#page=54|54]], [[ofdm_goldsmith_slides.pdf#page=56|56]], [[ofdm_goldsmith_slides.pdf#page=58|58]]

1. Multiportante: S/P in $N$ flussi a $R_b/N$; FDM a bande separate, OFDM a bande sovrapposte e ortogonali. L'ortogonalità è una proprietà delle forme d'onda su un intervallo finito.
2. $\phi_i(t)=R_{T_u}(t)e^{j2\pi it/T_u}$, $\Delta f=1/T_u$; $\langle\phi_k(t-mT_u),\phi_i(t-nT_u)\rangle=\delta_{k-i}\delta_{m-n}$.
3. Prodotto scalare con frequenze generiche: $e^{j\pi\nu T_u}\text{sinc}(\nu T_u)$, nullo per $\nu T_u$ intero non nullo; spaziatura minima $1/T_u$.
4. ISI = termini con $n\neq m$; ICI = termini con $n=m$, $k\neq i$. In AWGN ideale $r_i[n]=a_i[n]+w_i[n]$, $w_i[n]\sim\mathcal{CN}(0,N_0)$ indipendenti.
5. Segnale ciclostazionario; $S_{xx}(f)=E_s\sum_i\text{sinc}^2[T_u(f-i/T_u)]$. La sovrapposizione dimezza circa la banda rispetto alla FDM.
6. Canale dispersivo: guardia vuota non basta; prefisso ciclico con $T_g\ge T_h$ ⇒ niente ISI, sottoportanti autofunzioni ⇒ $r_i[n]=H(i/T_u)a_i[n]+w_i[n]$, niente ICI.
7. Campionando a $T_c=T_u/N$: $x_n[q]=\text{IDFT}\{a_i[n]\}$; $\mathbf x_n=\mathbf F_N^H\mathbf a_n$; FFT $O(N\log N)$.
8. A tempo discreto: con $L_{cp}\ge L_h$ la convoluzione diventa circolare e $Y_n[k]=H[k]a_k[n]+W_n[k]$: matrice diagonale.
9. Equalizzazione a una presa: ZF (rumore $N_0/\lvert H[k]\rvert^2$) o LMMSE; il CP non elimina i nulli spettrali ⇒ codifica, interleaving, modulazione adattativa.
10. Prezzo del CP: $\eta_{cp}=N/(N+L_{cp})$; $R_b=N_d\log_2M/(T_u+T_g)$. 802.11a: $T_u=3.2\ \mu$s, $T_g=0.8\ \mu$s, 48 portanti dati, da 12 a 72 Mbit/s non codificati.
11. Limiti: PAPR fino a $N$; offset di frequenza ⇒ ICI con coefficienti $C_m(\epsilon_f)$; offset di tempo dentro il CP ⇒ rampa di fase. $N$ grande: meno overhead, più sensibilità all'offset, più PAPR.

## Nuova versione delle slide (30/11) · nuova versione [[ofdm_goldsmith_slides(new).pdf#page=1|p. 1]]–[[ofdm_goldsmith_slides(new).pdf#page=46|46]]

La docente ha caricato una versione aggiornata, `ofdm_goldsmith_slides(new).pdf`: 44 slide più 2 pagine di soli appunti (p. 14 e 16), 46 pagine. Corrispondenza: slide 1–13 = p. 1–13, slide 14 = p. 15, slide 15–44 = p. 17–46. Le slide sono riscritte in modo più compatto e diverse sono accorpate (12–13, 15–16, 21–22, 31–32, 34–35, 37–38, 43 e 45, 51–52 della prima versione). La corrispondenza completa è all'inizio della Lezione 15 in [[corso-completo]].

**Tolto:** la nota sulla normalizzazione su $T$ (slide 26); l'autocorrelazione ciclostazionaria (slide 15), sostituita dal richiamo alla PSD di una modulazione lineare; il modello discreto con i coefficienti $C_m(\epsilon_f)$ (slide 52), sostituito dalla forma chiusa con la sinc. Gli appunti della prima versione (p. 4, 9, 10, 13, 14) non ci sono più e restano citati dal vecchio PDF.

**Aggiunto o cambiato:**
1. Simbolo lungo ⇒ poca memoria del canale (slide 2); ogni ramo FDM è una modulazione lineare (slide 4); le bande di guardia sprecano banda (slide 5).
2. Figura dei cicli: in $[0,T_u)$ la sottoportante $i$ compie esattamente $i$ cicli (slide 8).
3. Appunti a lezione di p. 9: ISI tra blocchi detta **IBI**; nella FDM bastava l'ortogonalità temporale, nell'OFDM serve la biortogonalità.
4. Appunti di p. 12: errore di sincronizzazione in tempo ⇒ ISI, in frequenza ⇒ ICI.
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

## Terza versione delle slide (1/12) · new2 [[ofdm_goldsmith_slides(new2).pdf#page=1|p. 1]]–[[ofdm_goldsmith_slides(new2).pdf#page=44|44]]

`ofdm_goldsmith_slides(new2).pdf`: 44 pagine, le stesse 44 slide della nuova versione **senza appunti a mano** (mancano anche le due pagine di soli appunti, p. 14 e 16). Corrispondenza: p. 1–13 = p. 1–13, p. 14 = p. 15, p. 15–44 = p. 17–46 della nuova versione. Confrontata pagina per pagina, sia sul testo sia pixel per pixel: nessuna aggiunta né correzione, solo la codifica dei simboli e il testo delle figure, ora leggibili come testo. Non c'è niente da aggiungere al wiki; gli appunti della lezione restano citati da `ofdm_goldsmith_slides(new).pdf`.

## Concetti introdotti

- [[ofdm]]
- [[prefisso-ciclico]]
- [[ofdm-con-fft]]
- [[equalizzazione-ofdm]]
- [[limiti-dell-ofdm]]
- entità: [[ieee-802-11a]], [[fft]]
- esercizi: [[dimensionamento-ofdm]]

## Domande aperte · [[ofdm_goldsmith_slides.pdf#page=31|p. 31]]

- La slide 26 cita "gli appunti a mano della lezione" con impulsi normalizzati su $T=T_u+T_g$: in questo PDF non ci sono appunti con quella normalizzazione. Quella convenzione è la stessa delle note di Gelli (approfondimento, [[multiportante-ofdm-dmt-gelli]]), che danno $r_i(n)=\frac{T_u}{T}a_i(n)H(i/T_u)$.
- Il PDF non tratta come si stimano in pratica $H[k]$, l'offset di frequenza e il timing in un sistema OFDM (solo l'accenno ai piloti della slide 41 e il rinvio alla stima di canale della slide 39). La nuova versione aggiunge solo che $H[k]$ si stima con simboli pilota noti (slide 32), senza dire come.
- Nella nuova versione la slide 11 ha l'annotazione «da vedere» sul $-1$ di $\frac{e^{j2\pi\nu T_u}-1}{j2\pi\nu T_u}$: il passaggio è espanso in [[ofdm]] (derivazione della condizione sinc).

## Domande da esame

- Perché un sistema multiportante combatte l'ISI? Che differenza c'è tra FDM e OFDM?
- Scrivi gli impulsi OFDM e dimostra che sono ortonormali. Perché la spaziatura minima è $1/T_u$?
- Che cosa sono ISI e ICI nella statistica di decisione di un sistema multiportante? Quando si annullano?
- Ricava la statistica del rumore all'uscita dei correlatori OFDM.
- Ricava la PSD di un segnale OFDM. Perché il segnale è ciclostazionario?
- Che cos'è il prefisso ciclico? Perché una guardia vuota non basta? Qual è la condizione sulla sua durata?
- Dimostra che con il CP l'uscita del correlatore $i$ è $H(i/T_u)a_i[n]+w_i[n]$.
- Come si realizza l'OFDM con IFFT/FFT? Disegna trasmettitore e ricevitore in banda base.
- Perché il CP trasforma la convoluzione lineare in circolare? Ricava $Y_n[k]=H[k]a_k[n]+W_n[k]$.
- Equalizzazione a una presa: ZF e MMSE. Che succede su un nullo spettrale?
- Quanto costa il CP? Calcola efficienza e bit rate di un sistema dato (esempio 802.11a).
- Che cos'è il PAPR e perché è un problema? Qual è il caso peggiore?
- Perché l'OFDM è sensibile agli offset di frequenza? Che effetto ha un errore di timing dentro il CP?
- Come si sceglie il numero di sottoportanti?

_Aggiornato: 2026-12-01 — terza versione (new2): identica alla nuova senza appunti; 2026-11-30 — sezione sulla nuova versione delle slide (ofdm_goldsmith_slides(new).pdf); 2026-11-27 — creazione (ingest di ofdm_goldsmith_slides.pdf, Lezione 15)_
