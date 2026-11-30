---
tipo: esercizio
argomento: "dimensionamento di un sistema OFDM: spaziatura, prefisso ciclico, efficienza, bit rate, banda"
difficoltà: bassa
---

# Dimensionamento di un sistema OFDM

## Metodo · [[ofdm_goldsmith_slides.pdf#page=11|p. 11]], [[ofdm_goldsmith_slides.pdf#page=48|48]]–[[ofdm_goldsmith_slides.pdf#page=51|51]]

Si applica quando si danno il passo di campionamento (o la banda), il numero di punti della IFFT e la memoria del canale, e si chiedono i tempi del simbolo OFDM, la lunghezza del prefisso, l'efficienza e il bit rate. È una catena di definizioni:

1. **Campionamento**: $T_c=1/B$ se si dà la banda $B$ del canale.
2. **Tempo utile e spaziatura**: $T_u=NT_c$, $\Delta f=1/T_u=B/N$.
3. **Prefisso**: scegliere $L_{cp}$ con $T_g=L_{cp}T_c\ge T_h$ (memoria del canale), cioè $L_{cp}\ge\lceil T_h/T_c\rceil$.
4. **Durata del simbolo OFDM**: $T=T_u+T_g$, $P=N+L_{cp}$ campioni.
5. **Efficienza**: $\eta_{cp}=N/(N+L_{cp})=T_u/T$.
6. **Bit rate lordo**: $R_b=N_d\log_2M/T$ con $N_d$ portanti dati; netto: moltiplicare per il tasso del codice.

## Formule usate

- [[ofdm]] — $\Delta f=1/T_u$; banda con sottocanali sovrapposti.
- [[prefisso-ciclico]] — $T_g\ge T_h$, $\eta_{cp}=N/(N+L_{cp})$, $R_b=\frac{N_d\log_2M}{T_u}\cdot\frac{N}{N+L_{cp}}$.
- [[limiti-dell-ofdm]] — offset normalizzato $\epsilon_f=\delta f/\Delta f$, PAPR massimo $N$.

## Casi svolti

### Caso 1 — Scelta del prefisso (Goldsmith, esempio 12.4) · [[ofdm_goldsmith_slides.pdf#page=49|p. 49]]

**Traccia:** canale campionato con $T_c=1\ \mu$s e memoria massima $5\ \mu$s; $N=128$, $L_{cp}=8$; tutti i 128 toni in 16-QAM non codificata. Calcolare $T_u$, $T_g$, $T$, $\eta_{cp}$ e il bit rate lordo.

**Svolgimento:**

$$
\begin{aligned}
T_u&=NT_c=128\cdot1\ \mu\text{s}=128\ \mu\text{s} && \text{passo 2}\\
T_g&=L_{cp}T_c=8\ \mu\text{s}>5\ \mu\text{s} && \text{passo 3: il CP copre la memoria}\\
T&=T_u+T_g=136\ \mu\text{s} && \text{passo 4}\\
\eta_{cp}&=\frac{128}{136}\approx0.941 && \text{passo 5}\\
R_b&=\frac{128\cdot\log_216}{136\ \mu\text{s}}=\frac{512\ \text{bit}}{1.36\cdot10^{-4}\ \text{s}}\approx3.76\ \text{Mbit/s} && \text{passo 6}
\end{aligned}
$$

**Risultato:** $T=136\ \mu$s, $\eta_{cp}\approx94.1\%$, $R_b\approx3.76$ Mbit/s.
**Verifica:** basterebbe $L_{cp}=5$; con 8 si ha margine. Con $\Delta f=1/128\ \mu\text{s}\approx7.8$ kHz.

### Caso 1b — Scelta del prefisso più corto, $L_{cp}=5$ (nuova versione delle slide) · nuova versione [[ofdm_goldsmith_slides(new).pdf#page=39|p. 39]]

> ⚠️ Contraddizione: la nuova versione delle slide rifà il Caso 1 con $L_{cp}=5$ invece di 8, e quindi cambia i numeri ($T=133\ \mu$s invece di 136). Non è un errore: sceglie il prefisso più corto che rispetta la condizione $T_g\ge T_h$. Per l'esame vale la versione nuova.

**Traccia:** sistema con $T_c=1\ \mu$s (banda di 1 MHz), canale con memoria $T_h=5\ \mu$s, $N=128$ sottoportanti. Scegliere il CP e calcolare $T_u$, $T_g$, $T$, $\eta_{cp}$ e il bit rate con 16-QAM non codificata su tutte le sottoportanti; confrontarlo con il caso senza CP.

**Svolgimento:**

$$
\begin{aligned}
L_{cp}T_c&\ge T_h\ \Rightarrow\ L_{cp}\ge\frac{5\ \mu\text{s}}{1\ \mu\text{s}}=5\ \Rightarrow\ L_{cp}=5 && \text{passo 3: il più corto ammesso}\\
T_u&=NT_c=128\cdot1\ \mu\text{s}=128\ \mu\text{s} && \text{passo 2}\\
T_g&=L_{cp}T_c=5\cdot1\ \mu\text{s}=5\ \mu\text{s} && T_g=T_h\text{: condizione rispettata al limite}\\
T&=T_u+T_g=128+5=133\ \mu\text{s} && \text{passo 4}\\
\eta_{cp}&=\frac{N}{N+L_{cp}}=\frac{128}{133}=0.9624\approx96.2\% && \text{passo 5}\\
R_b&=\frac{N\log_2M}{T}=\frac{128\cdot4\ \text{bit}}{133\cdot10^{-6}\ \text{s}}=\frac{512}{1.33\cdot10^{-4}}\ \text{bit/s}\approx3.85\ \text{Mbit/s} && \text{passo 6, } \log_216=4\\
R_b^{\text{senza CP}}&=\frac{512\ \text{bit}}{128\cdot10^{-6}\ \text{s}}=4\ \text{Mbit/s} && T=T_u\\
1-\eta_{cp}&=\frac{5}{133}\approx3.8\% && \text{perdita relativa di rate}
\end{aligned}
$$

**Risultato:** $L_{cp}=5$, $T_u=128\ \mu$s, $T_g=5\ \mu$s, $T=133\ \mu$s, $\eta_{cp}\approx96.2\%$, $R_b\approx3.85$ Mbit/s contro 4 Mbit/s senza CP: **il CP costa meno del 4%**.
**Verifica:** $3.85/4=0.962=\eta_{cp}$ ✓: il rate si riduce esattamente del fattore $\eta_{cp}$. Rispetto al Caso 1, 3 campioni di CP in meno fanno guadagnare $3.85-3.76\approx0.09$ Mbit/s, ma tolgono ogni margine: se la memoria reale fosse appena più lunga di $5\ \mu$s comparirebbero ISI e ICI.

### Caso 2 — IEEE 802.11a · [[ofdm_goldsmith_slides.pdf#page=51|p. 51]], [[ofdm_goldsmith_slides.pdf#page=52|52]]

**Traccia:** canale da 20 MHz, $N=64$, $L_{cp}=16$, 48 portanti dati. Calcolare tempi, frazione di prefisso e bit rate non codificati.

**Svolgimento:**

$$
\begin{aligned}
T_c&=1/(20\ \text{MHz})=0.05\ \mu\text{s},\qquad \Delta f=20\ \text{MHz}/64=312.5\ \text{kHz} && \text{passi 1–2}\\
T_u&=64\cdot0.05\ \mu\text{s}=3.2\ \mu\text{s},\qquad T_g=16\cdot0.05\ \mu\text{s}=0.8\ \mu\text{s} && \text{passi 2–3}\\
T&=4\ \mu\text{s},\qquad L_{cp}/P=16/80=20\%,\qquad \eta_{cp}=64/80=80\% && \text{passi 4–5}\\
R_b&=\frac{48\log_2M}{4\ \mu\text{s}}=12\log_2M\ \text{Mbit/s} && \text{passo 6}
\end{aligned}
$$

**Risultato:** 12, 24, 48, 72 Mbit/s per BPSK, QPSK, 16-QAM, 64-QAM; con codice di tasso 1/2 in BPSK, 6 Mbit/s.
**Verifica:** $T_u=1/\Delta f$ ✓; il canale deve avere memoria $\le0.8\ \mu$s.

#### Caso 2, aggiunte della nuova versione · nuova versione [[ofdm_goldsmith_slides(new).pdf#page=40|p. 40]], [[ofdm_goldsmith_slides(new).pdf#page=41|41]]

Un CP di $0.8\ \mu$s basta per gli **ambienti indoor**. Delle 64 sottoportanti, le 16 che non portano dati portano piloti o restano vuote. Con codice di tasso $r=3/4$ in 64-QAM:

$$R_{b,\text{netto}}=r\cdot R_b=\frac34\cdot72\ \text{Mbit/s}=54\ \text{Mbit/s}$$

### Caso 3 — Overhead del CP al variare di $N$ · [[ofdm_goldsmith_slides.pdf#page=58|p. 58]]

**Traccia:** $T_c$ fisso, $L_{cp}=8$; confrontare $N=16,64,128$.

**Svolgimento:** frazione di CP $=L_{cp}/(N+L_{cp})$: $8/24=33.3\%$, $8/72=11.1\%$, $8/136=5.9\%$; spaziatura $1/(NT_c)$: $1/(16T_c)$, $1/(64T_c)$, $1/(128T_c)$.
**Risultato:** $N$ grande ⇒ overhead piccolo ma $\Delta f$ piccolo, quindi a parità di $\delta f$ l'offset normalizzato $\epsilon_f=\delta f\,NT_c$ cresce (8 volte da 16 a 128) e cresce il PAPR possibile ($10\log_{10}N$: 12 dB, 18 dB, 21 dB).

### Caso 4 — Banda con e senza sovrapposizione (Goldsmith, esempi 12.2–12.3) · [[ofdm_goldsmith_slides.pdf#page=22|p. 22]]

**Traccia:** $N=128$ sottocanali, $T_u=0.2$ ms, coseno rialzato con $\beta=1$, margine $\varepsilon=0.1$. Confrontare la banda FDM con quella a sottocanali sovrapposti.

**Svolgimento:**

$$
\begin{aligned}
B_{FDM}&\simeq\frac{N(1+\beta+\varepsilon)}{T_u}=\frac{128\cdot2.1}{2\cdot10^{-4}\ \text{s}}=1.344\ \text{MHz} && \text{bande separate}\\
B_{overlap}&\simeq\frac{N+\beta+\varepsilon}{T_u}=\frac{129.1}{2\cdot10^{-4}\ \text{s}}\approx0.646\ \text{MHz} && \text{portanti a }1/T_u
\end{aligned}
$$

**Risultato:** la sovrapposizione riduce la banda a circa il 48%.

### Caso 4b — La stessa banda senza margine (nuova versione delle slide) · nuova versione [[ofdm_goldsmith_slides(new).pdf#page=17|p. 17]]

**Traccia:** come il Caso 4, ma senza margine ai bordi e con il roll-off chiamato $\alpha=1$.

**Svolgimento:**

$$
\begin{aligned}
B_{FDM}&=\frac{N(1+\alpha)}{T_u}=\frac{128\cdot2}{2\cdot10^{-4}\ \text{s}}=1.28\ \text{MHz} && \text{bande separate}\\
B_{overlap}&\simeq\frac{N+\alpha}{T_u}=\frac{129}{2\cdot10^{-4}\ \text{s}}=0.645\ \text{MHz} && \text{solo i due sottocanali esterni aggiungono il roll-off}
\end{aligned}
$$

**Risultato:** $B_{FDM}=1.28$ MHz, $B_{overlap}\simeq0.645$ MHz: circa la metà (50.4%). La derivazione di $(N+\alpha)/T_u$ è in [[ofdm]]. Gli appunti ricordano che alla $B_{FDM}$ andrebbe aggiunta anche la banda di guardia.

### Caso 5 — Nullo spettrale di un canale a due prese · [[ofdm_goldsmith_slides.pdf#page=43|p. 43]]

**Traccia:** $h[0]=h[1]=1$, $N=16$. Quali sottoportanti sono perse?

**Svolgimento:** $\lvert H[k]\rvert^2=4\cos^2(\pi k/16)$ ([[equalizzazione-ofdm]]) si annulla per $\pi k/16=\pi/2$, cioè $k=8$.
**Risultato:** il tono 8 è perso: nessun equalizzatore lo recupera; servono codifica e interleaving o non usarlo per i dati.

## Trappole

- $T_u$ **non** è la durata del simbolo OFDM trasmesso: con il prefisso è $T=T_u+T_g$. Il bit rate si divide per $T$, la spaziatura è $1/T_u$.
- Il CP si dimensiona sulla **memoria del canale** ($T_h$), non come percentuale fissa del simbolo.
- Il bit rate lordo usa le **portanti dati** ($N_d$), non tutte le $N$ posizioni della IFFT (in 802.11a 48 su 64).
- Rate lordo ≠ rate netto: va moltiplicato per il tasso del codice.
- La DFT del canale $H[k]$ è non unitaria (senza $1/\sqrt N$), mentre quella dei simboli è unitaria.

_Aggiornato: 2026-11-30 — casi 1b e 4b e aggiunte al caso 2 dalla nuova versione delle slide (ofdm_goldsmith_slides(new).pdf); 2026-11-27 — creazione (Lezione 15: esempi numerici delle slide 17, 38, 44, 46–47, 53)_
