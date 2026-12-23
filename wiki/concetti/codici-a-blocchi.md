---
tipo: concetto
importanza_esame: alta
prerequisiti: [rivelazione-map-ml]
fonti_pdf: ["13 - Codifica_canale.pdf#page=4"]
---
# Codici a blocchi

## Definizione · [[13 - Codifica_canale.pdf#page=4|p. 4]]–[[13 - Codifica_canale.pdf#page=9|p. 9]]

Un LBC binario è un sottospazio di dimensione $k$ nello spazio delle stringhe di lunghezza $n$. I $k$ coefficienti della combinazione delle righe di $G$ ammettono ciascuno due scelte indipendenti. Si generano dunque $2^k$ parole distinte su $2^n$ ricevibili.

## Formule · [[13 - Codifica_canale.pdf#page=10|p. 10]]–[[13 - Codifica_canale.pdf#page=19|p. 19]]

Con $G=[I_k\ P]$ e $H=[P^T\ I_{n-k}]$ la sindrome di $r$ è $s=rH^T$. Le $n-k$ componenti sono bit di controllo indipendenti grazie al blocco identità. Per un singolo errore nella posizione $j$, moltiplicare il vettore unitario per $H^T$ estrae esattamente la colonna $j$ di $H$, trasposta.

## Derivazioni

### Derivazione — Singleton e sfere di Hamming · [[13 - Codifica_canale.pdf#page=9|p. 9]]–[[13 - Codifica_canale.pdf#page=11|p. 11]], [[13 - Codifica_canale.pdf#page=25|p. 25]]

1. La somma di due parole distinte è una parola non nulla. Ogni parola non nulla è anche la somma di se stessa e zero. Minimizzare la distanza equivale quindi a minimizzare il peso non nullo.
2. Cancelliamo le stesse $d_{\min}-1$ coordinate da ogni parola. Due parole diverse restano distinguibili perché differivano in almeno $d_{\min}$ posizioni.
3. Occorre spazio per tutte le parole residue, quindi $2^k\le2^{n-d_{\min}+1}$. Prendendo il logaritmo in base due si ottiene $d_{\min}\le n-k+1$.
4. Se $r$ distasse al più $t$ da due parole, queste disterebbero al più $2t$ per la disuguaglianza triangolare. Per evitare ambiguità basta $2t<d_{\min}$, ossia $t=\lfloor(d_{\min}-1)/2\rfloor$.

### Derivazione — Perché scegliere il peso minimo · [[13 - Codifica_canale.pdf#page=17|p. 17]]–[[13 - Codifica_canale.pdf#page=19|p. 19]], [[13 - Codifica_canale.pdf#page=24|p. 24]]

Fissato un errore compatibile $e_0$, ogni altro errore con quella sindrome soddisfa $(e+e_0)H^T=0$. Quindi $e=e_0+c$ con $c$ una delle $2^k$ parole. Su bit indipendenti con probabilità d'inversione $p<1/2$, una specifica configurazione di peso $w$ ha probabilità $(1-p)^n[p/(1-p)]^w$. Il rapporto è minore di uno, perciò la configurazione più probabile minimizza $w$. Sottrarre e sommare coincidono in binario.

### Derivazione — Correlatore e guadagno · [[13 - Codifica_canale.pdf#page=26|p. 26]]–[[13 - Codifica_canale.pdf#page=32|p. 32]]

Per $x_j=\sqrt{E_c}(2c_j-1)$ sviluppiamo il costo su AWGN:

$$
\sum_j(r_j-x_j)^2=\sum_jr_j^2+nE_c-2\sqrt{E_c}\sum_jr_j(2c_j-1).
$$

I primi due termini sono costanti. Minimizzare significa massimizzare l'ultima somma. Un campione vicino a zero pesa poco, mentre HDD lo tratta come un bit sicuro. Due parole distanti $d$ differiscono di $2\sqrt{E_c}$ in ciascuna delle $d$ coordinate discordi. Il quadrato della distanza è $4dE_c$. Dividendo il minimo per $4E_b$ della BPSK senza codice si trova $R_cd_{\min}$, perché $nE_c=kE_b$. È un confronto geometrico, non tiene conto del numero dei vicini. Nelle due stime delle slide il rapporto è 2 e $10\log_{10}2\simeq3{,}01$ dB.

### Derivazione — Probabilità prima del decodificatore · [[13 - Codifica_canale.pdf#page=27|p. 27]]–[[13 - Codifica_canale.pdf#page=30|p. 30]]

Con BPSK equiprobabile si confronta il campione con zero. Se è stato inviato il simbolo positivo, l’errore richiede $n<-\sqrt{E_c}$. Per simmetria la probabilità è identica per il simbolo negativo. Dividendo per la deviazione standard $\sqrt{N_0/2}$ si passa alla normale standard.

$$
p=Q\left(\frac{\sqrt{E_c}}{\sqrt{N_0/2}}\right)
 =Q\left(\sqrt{\frac{2R_c E_b}{N_0}}\right).
$$

Per il codice di Hamming $(7,4)$ del grafico si ha $R_c=4/7$. Prima della correzione, a parità di $p$, occorre moltiplicare $E_b/N_0$ per $7/4$, cioè aggiungere $10\log_{10}(7/4)\simeq2{,}43$ dB. Questo spostamento riguarda l’uscita del solo demodulatore.

## Spiegazione · [[13 - Codifica_canale.pdf#page=33|p. 33]]–[[13 - Codifica_canale.pdf#page=38|p. 38]]

Hamming usa $2^m-1$ colonne non nulle e diverse. Nessuna singola colonna e nessuna coppia può dare somma nulla. La somma di due distinte è però una terza colonna, quindi esiste una parola di peso 3. Con la parità aggiuntiva ogni peso dispari cresce di uno. Il minimo passa a 4 ma $\lfloor3/2\rfloor=1$. Analogamente Golay passa da 7 a 8 e $\lfloor7/2\rfloor=3$. In Reed–Solomon si conta per simboli. Inserendo la distanza MDS nella formula di $t$ si trova $\lfloor(N-K)/2\rfloor$.

## Perché importa · [[13 - Codifica_canale.pdf#page=28|p. 28]]–[[13 - Codifica_canale.pdf#page=30|p. 30]]

In $kT_b$ secondi si devono trasmettere $n$ bit. Ogni bit dura $kT_b/n$ e, a potenza costante, riceve la stessa frazione dell'energia originaria. La decodifica deve compensare questa perdita.

## Connessioni

[[rivelazione-map-ml]] spiega la scelta di massima verosimiglianza. [[esempi-codifica-canale]] applica le verifiche di appartenenza.

## Fonti · [[13 - Codifica_canale.pdf#page=4|p. 4]]–[[13 - Codifica_canale.pdf#page=38|p. 38]]

[[codifica-canale]]

_Aggiornato: 2026-12-23 — Codifica di canale_
