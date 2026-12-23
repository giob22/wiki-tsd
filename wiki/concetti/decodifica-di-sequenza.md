---
tipo: concetto
importanza_esame: alta
prerequisiti: [codici-a-blocchi, rivelazione-map-ml]
fonti_pdf: ["13 - Codifica_canale.pdf#page=39"]
---
# Decodifica di sequenza e algoritmo di Viterbi

## Definizione · [[13 - Codifica_canale.pdf#page=39|p. 39]]–[[13 - Codifica_canale.pdf#page=45|p. 45]]

Un codificatore convoluzionale con memoria emette una terna nell'esempio, in generale $n$ bit, funzione dei $k$ bit correnti e dei $k(K-1)$ bit memorizzati. Nel trellis si replica l'insieme degli stati a ogni istante. Un cammino specifica insieme la sequenza di ingresso e quella di uscita.

## Formule · [[13 - Codifica_canale.pdf#page=44|p. 44]]–[[13 - Codifica_canale.pdf#page=48|p. 48]]

Per uno stato di arrivo $b$, con $a$ predecessore e $x(a,b)$ uscita attesa, il costo cumulativo è

$$
M_i(b)=\min_{a\to b}\{M_{i-1}(a)+D(r_i,x(a,b))\}.
$$

Si inizializza a zero lo stato di partenza e a infinito ogni altro stato. $D$ è la distanza di Hamming per HDD o la distanza euclidea al quadrato per SDD in AWGN.

## Derivazioni

### Derivazione — Dalla verosimiglianza al superstite · [[13 - Codifica_canale.pdf#page=44|p. 44]]–[[13 - Codifica_canale.pdf#page=48|p. 48]]

1. A sequenza fissata i campioni di rumore sono indipendenti. La verosimiglianza si fattorizza per istante e per componente.
2. Minimizzando il logaritmo negativo, ogni prodotto diventa una somma. Per una gaussiana di varianza comune $\sigma^2$ il termine variabile è $(r-x)^2/(2\sigma^2)$. Per HDD ogni bit diverso aggiunge $\log((1-p)/p)$ rispetto a uno uguale, positivo se $p<1/2$.
3. Eliminando costanti e fattori positivi si ottengono le due distanze. Se due percorsi arrivano nello stesso stato con $M_A<M_B$, per ogni prosecuzione comune di costo $C$ vale $M_A+C<M_B+C$. Basta salvare il predecessore di A. In parità si può tenere uno dei due.

### Derivazione — Numero di confronti · [[13 - Codifica_canale.pdf#page=41|p. 41]]–[[13 - Codifica_canale.pdf#page=43|p. 43]], [[13 - Codifica_canale.pdf#page=58|p. 58]]

I $K-1$ gruppi in memoria ammettono ciascuno $2^k$ valori. Perciò gli stati sono $(2^k)^{K-1}$. A regime ogni stato ha $2^k$ rami entranti, uno per ciascun possibile gruppo uscito dal registro. Si valutano $2^{kK}$ metriche per passo, quindi $L2^{kK}$ su $L$ passi a regime. Con $k=1,K=3$ sono quattro stati e otto rami per passo.

## Spiegazione · [[13 - Codifica_canale.pdf#page=59|p. 59]]–[[13 - Codifica_canale.pdf#page=62|p. 62]]

Il trellis non impedisce a un fade profondo di colpire molte decisioni successive. L'interleaver trasmette prima la prima colonna di $d$ parole, poi la seconda e così via. Fra due bit della stessa parola inserisce $d-1$ bit altrui. Un burst lungo al più $d$ colpisce al massimo un bit per riga. Il ricevitore deve invertire la permutazione prima di calcolare le metriche.

## Perché importa · [[13 - Codifica_canale.pdf#page=60|p. 60]]–[[13 - Codifica_canale.pdf#page=62|p. 62]]

Per separare due simboli di almeno un tempo di coerenza si impone $dT_s\ge T_{\rm coh}$. Dividendo per $T_s>0$ e arrotondando in alto si ottiene $d\ge\lceil T_{\rm coh}/T_s\rceil$, con $T_{\rm coh}\simeq1/B_D$.

## Connessioni

[[algoritmo-di-viterbi]] collega i due impieghi del trellis nella MLSE e nella decodifica. [[esempi-codifica-canale]] ricostruisce i superstiti. [[equalizzazione-ofdm]] mostra perché distribuire gli errori è utile anche fra sottoportanti.

## Fonti · [[13 - Codifica_canale.pdf#page=39|p. 39]]–[[13 - Codifica_canale.pdf#page=62|p. 62]]

[[codifica-canale]]

_Aggiornato: 2026-12-23 — Codifica di canale_
