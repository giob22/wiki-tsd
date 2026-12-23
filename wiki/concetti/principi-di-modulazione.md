---
tipo: concetto
importanza_esame: alta
prerequisiti: ["modulazione-digitale", "inviluppo-complesso"]
fonti_pdf: ["07 - Modulazione.pdf#page=2", "07 - Modulazione.pdf#page=4", "07 - Modulazione.pdf#page=6", "07 - Modulazione.pdf#page=8"]
---

# Principi di modulazione

## Definizione · [[07 - Modulazione.pdf#page=2|p. 2]]–[[07 - Modulazione.pdf#page=5|p. 5]]

Il **modulatore digitale** trasforma una sequenza di bit in una sequenza di forme d'onda trasmissibili. È composto da due stadi in cascata: il **mapper**, che raggruppa i bit in **simboli** (blocchi di $h$ bit, $M=2^h$ valori possibili), e il **generatore di forme d'onda**, che associa a ogni simbolo una delle $M$ forme d'onda disponibili. La corrispondenza può essere **senza memoria** (la forma d'onda dipende solo dal simbolo corrente) o **con memoria** (dipende anche dagli $L$ simboli precedenti).

## Formule · [[07 - Modulazione.pdf#page=2|p. 2]], [[07 - Modulazione.pdf#page=4|p. 4]], [[07 - Modulazione.pdf#page=6|p. 6]]

| Formula | Significato |
|---|---|
| $R_b=1/T_b$ | bit rate (raw: include ridondanza e protocollo) [bit/s] |
| $\xi_k=[b_k,\dots,b_{k+h-1}]$, $M=2^h$ | simbolo di sorgente (messaggio) |
| $T=hT_b$ | periodo di simbolo [s] |
| $R_s=\frac1T=\frac{R_b}{\log_2M}$ | symbol rate o baud rate [baud] |
| $s_i(t)=(2i-1-M)A$ su $[0,T)$ | esempio di Benedetto-Biglieri (livelli equispaziati) |

> 🧮 Formula chiave: $R_s=\dfrac{R_b}{\log_2M}$.

Simboli: $b_k$ bit; $h$ bit per simbolo; $T_b$ [s] periodo di bit; $A$ [V] ampiezza.

## Derivazioni

### Derivazione — Baud rate · [[07 - Modulazione.pdf#page=4|p. 4]]
**Fonte:** slide 3.

$$
\begin{aligned}
T&=hT_b && \text{un simbolo raccoglie } h \text{ bit, che arrivano ogni } T_b\\
R_s&=\frac1T=\frac{1}{hT_b}=\frac{R_b}{h}=\frac{R_b}{\log_2M} && h=\log_2M
\end{aligned}
$$

**Numeri** (esempio della slide 4): con $M=8$ ($h=3$) il simbolo dura $3T_b$ e $R_s=R_b/3$.
**Sanity check:** $M=2$ dà $R_s=R_b$: un simbolo per bit.

### Derivazione — Perché $M$ grande riduce la banda e costa potenza · [[07 - Modulazione.pdf#page=8|p. 8]]–[[07 - Modulazione.pdf#page=11|p. 11]]
**Fonte:** slide 6 e appunti p. 9–11, enunciati qualitativi.

> 🧩 Derivazione mia, con i numeri dell'esempio. Impulsi rettangolari di durata $T$ hanno spettro $\propto\text{sinc}^2(fT)$, con primo zero a $1/T$ (appunti p. 11):

$$
\begin{aligned}
B_{\text{primo zero}}&\approx\frac1T=\frac{1}{T_b\log_2M} && \text{la banda si riduce di } \log_2M\\
\overline{s^2}&=\frac1M\sum_{i=1}^M\big[(2i-1-M)A\big]^2=\frac{(M^2-1)A^2}{3} && \text{valor quadratico medio dei livelli equiprobabili}\\
d_{min}&=2A && \text{distanza tra livelli adiacenti}
\end{aligned}
$$

A potenza media fissata, $A^2=3\,\overline{s^2}/(M^2-1)$: con più livelli la distanza tra quelli adiacenti si riduce come $1/\sqrt{M^2-1}$ e il rumore li confonde più facilmente. È il **compromesso potenza-banda**.

## Spiegazione · [[07 - Modulazione.pdf#page=3|p. 3]], [[07 - Modulazione.pdf#page=5|p. 5]], [[07 - Modulazione.pdf#page=9|p. 9]]–[[07 - Modulazione.pdf#page=11|p. 11]]

Il modulatore è il punto in cui i bit diventano segnale. Prima i bit vengono **raggruppati**: con $h$ bit per simbolo si ha un alfabeto di $M=2^h$ simboli, e ne parte uno ogni $T=hT_b$ secondi. Poi ogni simbolo diventa una **forma d'onda**. Il bit rate che entra è «raw»: conta anche i bit di ridondanza della codifica di canale e quelli di protocollo.

**Complessità.** Immagina due livelli, basso e alto. Con gli impulsi rettangolari, passare da basso ad alto fa fare un salto al segnale. Con la memoria, il modulatore ricorda il livello precedente e può far salire il segnale gradualmente. Se era già alto, lo lascia alto. Smussare i salti fa risparmiare banda anche con lo stesso numero di livelli. Il costo è che il modulatore deve ricordare il livello precedente e calcolare il raccordo.

> 🎯 Esame: struttura del modulatore (mapper e generatore), bit rate e baud rate con la relazione $R_s=R_b/\log_2M$, modulazione con e senza memoria, compromesso potenza-banda-complessità con l'esempio $M=2,4,8$.

### Banda e potenza nello spettro

Immagina due spettri rettangolari. Il primo è largo **100 Hz** e alto **0,01 W/Hz**. Il secondo è largo **1.000 Hz** e alto **0,001 W/Hz**. Entrambi hanno un'area di **1 W**. Quindi un segnale può occupare più frequenze e avere la stessa potenza, se distribuisce meno potenza per hertz.

Sul grafico, il **budget di banda** riguarda la larghezza disponibile sull'asse delle frequenze. Il **budget di potenza** riguarda la massima area sotto l'intera curva della densità spettrale. Da quell'area, da sola, non puoi ricavare una larghezza.

### Dove nasce il compromesso tra 2-PAM e 8-PAM

Supponiamo di voler inviare **lo stesso numero di bit al secondo**, sullo **stesso canale**, rispettando **lo stesso tasso massimo di errori**.

1. **La 8-PAM usa meno banda.** La 2-PAM invia un bit per simbolo, mentre la 8-PAM ne invia tre. La 8-PAM può quindi usare impulsi tre volte più lunghi. Con gli impulsi rettangolari della lezione, il lobo principale della 8-PAM è largo un terzo di quello della 2-PAM.
2. **Alla stessa potenza, la 8-PAM è più sensibile al rumore.** Per far stare tutti gli otto livelli nello stesso budget di potenza media devi ridurre la distanza tra livelli vicini. Basta quindi uno spostamento più piccolo per superare una soglia di decisione. Puoi distanziare i livelli aumentando tutte le ampiezze, ma così cresce la potenza media.
3. **Il budget decide se puoi permetterti lo schema più stretto.** Se la 8-PAM fa troppi errori alla potenza disponibile e la 2-PAM rispetta invece il limite, scegli la 2-PAM e accetti una banda più larga.

Ecco il legame con la nota sulle ascisse. **Il budget di potenza può escludere uno schema più stretto perché, a quella potenza, commette troppi errori.** È la banda dello schema scelto che poi leggi sulle ascisse.

![[grafico-l8-banda-potenza.png|1000]]

*🧩 Spettri PAM con impulsi rettangolari e simboli indipendenti a media nulla, dalla forma $\mathrm{sinc}^2(fT)$ degli [[07 - Modulazione.pdf#page=11|appunti a p. 11]]. A sinistra, stessa larghezza del lobo principale e potenze diverse. A destra, stessa potenza e larghezze diverse. I lobi laterali oltre i primi zeri contribuiscono all'area totale.*

## Perché importa

Tutte le lezioni successive scelgono costellazioni (PAM, PSK, QAM, FSK) e ne misurano banda e probabilità d'errore: il compromesso potenza-banda introdotto qui diventa quantitativo con l'efficienza spettrale e l'efficienza in potenza ([[parametri-globali-modulazioni]]).

## Connessioni

- [[modulazione-digitale]] — la definizione generale e l'esempio binario della lezione su Rice.
- [[spazio-dei-segnali]] — come si rappresentano le $M$ forme d'onda con vettori.
- [[modulazione-lineare]] — il caso $s(t)=\sum_k\xi_kg_{TX}(t-kT)$, a cui appartiene l'esempio.
- [[parametri-globali-modulazioni]] — il compromesso potenza-banda in forma quantitativa.

## Fonti · [[07 - Modulazione.pdf#page=2|p. 2]]–[[07 - Modulazione.pdf#page=11|p. 11]]

[[principles-of-modulation]] — Modulazione.pdf, slide 2–6 e appunti.

_Aggiornato: 2026-12-23 — Rimandi ai PDF consolidati, spiegazione del compromesso potenza-banda e della complessità. Storico: 2026-11-16 — creazione da ingest Modulazione.pdf_
