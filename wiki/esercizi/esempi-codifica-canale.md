---
tipo: esercizio
argomento: "Codifica di canale"
difficoltà: media
---
# Parità, divisione binaria e Viterbi

## Metodo · [[13 - Codifica_canale.pdf#page=11|p. 11]], [[13 - Codifica_canale.pdf#page=22|p. 22]], [[13 - Codifica_canale.pdf#page=49|p. 49]]–[[13 - Codifica_canale.pdf#page=57|p. 57]]

Prima identificare il vincolo. Per un blocco si verifica la parità o il resto. Per una sequenza si ricostruisce lo stato prima di valutare l'uscita.

## Formule usate · [[13 - Codifica_canale.pdf#page=16|p. 16]]–[[13 - Codifica_canale.pdf#page=22|p. 22]], [[13 - Codifica_canale.pdf#page=42|p. 42]]–[[13 - Codifica_canale.pdf#page=48|p. 48]]

[[codici-a-blocchi]] per $cH^T=0$ e $c(X)=u(X)g(X)$. [[decodifica-di-sequenza]] per la ricorrenza del costo minimo.

## Casi svolti

### Parità pari · [[13 - Codifica_canale.pdf#page=11|p. 11]]–[[13 - Codifica_canale.pdf#page=16|p. 16]]

Per 001 il bit aggiunto è $0+0+1=1$, per 010 è $0+1+0=1$. Sommando le uscite si ottiene $0011+0101=0110$, proprio la codifica di 011. Le uscite dei tre ingressi unitari 100, 010, 001 sono le righe di $G$. La colonna di parità è tutta di uno, quindi $H=[1\ 1\ 1\ 1]$. Per 0110 la sindrome è $0+1+1+0=0$.

### Divisione per il generatore · [[13 - Codifica_canale.pdf#page=21|p. 21]]–[[13 - Codifica_canale.pdf#page=22|p. 22]]

1. Il termine dominante $X^6$ diviso per $X^3$ dà $X^3$. Si sottrae $X^3g=X^6+X^5+X^3$ con XOR.
2. Per $c_1=X^6+X^5+X^2+1$ resta $X^3+X^2+1=g$. Sottraendo $g$ resta zero. Quoziente $X^3+1$, parola valida.
3. Per $c_2=c_1+X^3$ la prima sottrazione cancella anche $X^3$. Resta $X^2+1$ di grado inferiore a tre. Quoziente $X^3$, parola non valida.

### Viterbi hard · [[13 - Codifica_canale.pdf#page=42|p. 42]]–[[13 - Codifica_canale.pdf#page=43|p. 43]], [[13 - Codifica_canale.pdf#page=49|p. 49]]–[[13 - Codifica_canale.pdf#page=57|p. 57]]

La tabella si ricava sostituendo l'ingresso $u$ e lo stato $ab$ in $(u,u+a+b,u+b)$ e spostando il registro a $ua$. In ogni cella si leggono stato successivo e terna emessa.

| Stato | Ingresso 0 | Ingresso 1 |
|---|---|---|
| 00 | 00 / 000 | 10 / 111 |
| 01 | 00 / 011 | 10 / 100 |
| 10 | 01 / 010 | 11 / 101 |
| 11 | 01 / 001 | 11 / 110 |

Partenza 00. Per 100 le distanze da 000 e 111 sono 1 e 2. Per 110 da 00 i costi diventano $1+2=3$ e $1+1=2$, da 10 diventano $2+1=3$ e $2+2=4$. Da qui si confrontano due candidati per stato. Ogni cella indica i costi cumulativi prima della selezione, ordinati per predecessore.

| Terna | 00 | 01 | 10 | 11 |
|---|---|---|---|---|
| 100 | 1 | — | 2 | — |
| 110 | 3 | 3 | 2 | 4 |
| 111 | 6 / **4** | **4** / 6 | **3** / 5 | **3** / 5 |
| 000 | **4** / 6 | 4 / 4 | 7 / **5** | 5 / 5 |
| 000 | **4** / 6 | 6 / 6 | 7 / **5** | 7 / 7 |

Per esempio al terzo passo in 00 entrano 000 e 011, entrambi da costo 3. Con 111 si aggiungono 3 e 1, dunque vince il ramo da 01. Il minimo finale 4 è in 00. Risalendo si leggono gli stati $00,00,00,01,10,00$ a ritroso. In avanti gli ingressi sono **10000**. Verifica diretta con XOR fra ricevuto e ricostruito: 011, 100, 100, 000, 000, in tutto quattro bit discordi.

## Trappole · [[13 - Codifica_canale.pdf#page=25|p. 25]]–[[13 - Codifica_canale.pdf#page=27|p. 27]], [[13 - Codifica_canale.pdf#page=47|p. 47]]–[[13 - Codifica_canale.pdf#page=48|p. 48]]

Una parità corretta non certifica l'assenza di errori. Nel trellis si confrontano solo percorsi che terminano nello stesso stato. Il bit di ingresso non coincide in generale con l'intera etichetta di ramo.

_Aggiornato: 2026-12-23 — Codifica di canale_
