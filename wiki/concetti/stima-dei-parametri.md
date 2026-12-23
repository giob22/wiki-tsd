---
tipo: concetto
importanza_esame: alta
prerequisiti: ["variabile-aleatoria-gaussiana", "probabilita-totale-e-bayes", "rivelazione-map-ml", "media-e-varianza"]
fonti_pdf: ["10 - Synchro_Kay_example.pdf#page=14", "10 - Synchro_Kay_example.pdf#page=16", "10 - Synchro_Kay_example.pdf#page=18", "10 - Synchro_Kay_example.pdf#page=20", "10 - Synchro_Kay_example.pdf#page=22", "10 - Synchro_Kay_example.pdf#page=24", "10 - Synchro_Kay_example.pdf#page=25", "10 - Synchro_Kay_example.pdf#page=26", "10 - Synchro_Kay_example.pdf#page=28", "10 - Synchro_Kay_example.pdf#page=29", "10 - Synchro_Kay_example.pdf#page=30", "10 - Synchro_Kay_example.pdf#page=32", "10 - Synchro_Kay_example.pdf#page=33"]
---

# Stima dei parametri

## Definizione · [[10 - Synchro_Kay_example.pdf#page=14|p. 14]], [[10 - Synchro_Kay_example.pdf#page=16|p. 16]], [[10 - Synchro_Kay_example.pdf#page=20|p. 20]], [[10 - Synchro_Kay_example.pdf#page=22|p. 22]]

Dato un insieme di $K$ dati $\mathbf y=[y(0),\dots,y(K-1)]$ che dipende da un parametro incognito $\theta$, uno **stimatore** è una funzione dei dati $\hat\theta=g(\mathbf y)$. I dati si descrivono con una **famiglia di pdf** $f(\mathbf y;\theta)$, una per ogni valore del parametro.

- **Approccio classico**: $\theta$ è deterministico ma incognito; non si può usare informazione a priori.
- **Approccio bayesiano**: $\theta$ è una variabile aleatoria con pdf $f(\theta)$; dati e parametro hanno la pdf congiunta $f(\mathbf y,\theta)=f(\mathbf y\mid\theta)f(\theta)$.
- **Stima a massima verosimiglianza** (MLE), nel quadro classico: $\hat\theta=\arg\max_\theta f(\mathbf y;\theta)=\arg\max_\theta\log f(\mathbf y;\theta)$. La pdf vista come funzione di $\theta$ a dati fissati è la **funzione di verosimiglianza** $\Lambda_\theta(\mathbf y)$.

## Formule · [[10 - Synchro_Kay_example.pdf#page=18|p. 18]], [[10 - Synchro_Kay_example.pdf#page=26|p. 26]]–[[10 - Synchro_Kay_example.pdf#page=30|p. 30]], [[10 - Synchro_Kay_example.pdf#page=33|p. 33]]

| Formula | Significato |
|---|---|
| $\hat A=\frac1K\sum_ky(k)$, $E[\hat A]=A$, $\text{Var}(\hat A)=\sigma^2/K$ | livello continuo nel rumore: media campionaria |
| $\hat A=\arg\max_A\sum_k\log f(y(k);A)$ | MLE con campioni indipendenti (3) |
| $\hat A=\frac1K\sum_ky(k)\,b(k)$ | stima d'ampiezza training-based |
| $f(y;A)=\frac12\mathcal N(y;-A,\sigma^2)+\frac12\mathcal N(y;A,\sigma^2)$ | verosimiglianza blind, miscela (6)–(7) |
| $\hat A=\frac1K\sum_ky(k)\tanh\big(\hat Ay(k)/\sigma^2\big)$ | stima d'ampiezza blind (equazione trascendente) |
| $\hat H_k=\arg\max_k\Lambda_k(y)$ | la rivelazione ML è la MLE di un parametro a $M$ valori (9) |

> 🧮 Formula chiave: training-based $\hat A=\frac1K\sum y(k)b(k)$; blind $\hat A=\frac1K\sum y(k)\tanh(\hat Ay(k)/\sigma^2)$.

Simboli: $y(k)$ campioni all'uscita di filtro adattato e campionatore (stessa unità del segnale, ad esempio V); $A$ ampiezza incognita; $b(k)\in\{\pm1\}$ simboli antipodali; $n(k)\sim\mathcal N(0,\sigma^2)$ rumore, con $\sigma^2$ in V²; $K$ numero di campioni.

## Derivazioni

### Derivazione — Media e varianza della media campionaria · [[10 - Synchro_Kay_example.pdf#page=18|p. 18]]
**Fonte:** la slide dà $E[\hat A]=A$ e $\text{Var}(\hat A)=\sigma^2/K$ senza passaggi.
**Si parte da:** $y(k)=A+n(k)$, $n(k)$ i.i.d. $\mathcal N(0,\sigma^2)$ ([[media-e-varianza]]).

> 🧩 Derivazione mia:

$$
\begin{aligned}
E[\hat A]&=\frac1K\sum_{k=0}^{K-1}E[A+n(k)]=\frac1K\cdot KA=A && \text{linearità, } E[n(k)]=0\\
\text{Var}(\hat A)&=\text{Var}\Big(\frac1K\sum_kn(k)\Big)=\frac1{K^2}\sum_k\text{Var}(n(k))=\frac{K\sigma^2}{K^2}=\frac{\sigma^2}{K} && A\text{ costante; } n(k)\text{ indipendenti}
\end{aligned}
$$

**Sanity check:** con $K=1$ si ritrova la varianza del singolo campione; per $K\to\infty$ la varianza va a zero (consistenza).
**Ipotesi:** rumore a media nulla (altrimenti lo stimatore è polarizzato) e campioni indipendenti (altrimenti compaiono le covarianze e la varianza non scende come $1/K$).

La media campionaria è anche la MLE di $A$: massimizzare $\sum_k\log\mathcal N(y(k);A,\sigma^2)$ equivale a minimizzare $\sum_k(y(k)-A)^2$, la cui derivata $-2\sum_k(y(k)-A)$ si annulla per $A=\frac1K\sum_ky(k)$ (🧩 osservazione mia, la slide non lo dice).

### Derivazione — Stima training-based · [[10 - Synchro_Kay_example.pdf#page=28|p. 28]]
**Fonte:** la slide dà il risultato «derivando rispetto ad $A$».
**Si parte da:** (3) con $f(y(k);A)=\mathcal N(y(k);Ab(k),\sigma^2)$.

$$
\begin{aligned}
\sum_k\log f(y(k);A)&=-\frac K2\log(2\pi\sigma^2)-\frac1{2\sigma^2}\sum_k\big(y(k)-Ab(k)\big)^2 && \text{log della gaussiana}\\
\arg\max_A(\cdot)&=\arg\min_A\sum_k\big(y(k)-Ab(k)\big)^2 && \text{il primo termine non dipende da } A\\
\frac{\partial}{\partial A}\sum_k(y(k)-Ab(k))^2&=-2\sum_kb(k)\big(y(k)-Ab(k)\big)=0 && \text{derivata nulla}\\
\sum_kb(k)y(k)&=A\sum_kb^2(k)=AK && b^2(k)=1\\
\hat A&=\frac1K\sum_ky(k)\,b(k)
\end{aligned}
$$

**Sanity check:** senza rumore $y(k)b(k)=Ab^2(k)=A$ per ogni $k$, e la media dà esattamente $A$.
**Ipotesi:** simboli noti e antipodali ($b^2=1$); rumore gaussiano bianco (campioni indipendenti). Per simboli complessi qualunque (🧩) lo stesso conto con $|y-Ab|^2$ dà $\hat A=\text{Re}\big\{\sum_kb^\ast(k)y(k)\big\}/\sum_k|b(k)|^2$ per $A$ reale.

### Derivazione — Stima blind e funzione tanh · [[10 - Synchro_Kay_example.pdf#page=29|p. 29]]–[[10 - Synchro_Kay_example.pdf#page=31|p. 31]]
**Fonte:** la slide scrive «it can be shown» e dà l'equazione trascendente.
**Si parte da:** la miscela (7) ([[probabilita-totale-e-bayes]]).

> 🧩 Derivazione mia:

$$
\begin{aligned}
f(y;A)&=\frac{1}{2\sqrt{2\pi\sigma^2}}\Big[e^{-\frac{(y+A)^2}{2\sigma^2}}+e^{-\frac{(y-A)^2}{2\sigma^2}}\Big] && \text{(7)}\\
&=\frac{1}{2\sqrt{2\pi\sigma^2}}\,e^{-\frac{y^2+A^2}{2\sigma^2}}\Big[e^{-\frac{Ay}{\sigma^2}}+e^{\frac{Ay}{\sigma^2}}\Big] && (y\pm A)^2=y^2+A^2\pm2Ay\\
&=\frac{1}{\sqrt{2\pi\sigma^2}}\,e^{-\frac{y^2+A^2}{2\sigma^2}}\cosh\Big(\frac{Ay}{\sigma^2}\Big) && \cosh x=\tfrac{e^x+e^{-x}}2\\
\log f(y;A)&=c-\frac{y^2+A^2}{2\sigma^2}+\log\cosh\Big(\frac{Ay}{\sigma^2}\Big) && c\text{ non dipende da } A\\
\frac{\partial}{\partial A}\log f(y;A)&=-\frac{A}{\sigma^2}+\frac{y}{\sigma^2}\tanh\Big(\frac{Ay}{\sigma^2}\Big) && \tfrac{d}{dx}\log\cosh x=\tanh x\\
\sum_{k=0}^{K-1}\Big[-\frac{A}{\sigma^2}+\frac{y(k)}{\sigma^2}\tanh\Big(\frac{Ay(k)}{\sigma^2}\Big)\Big]&=0 && \text{derivata della (3) nulla}\\
\hat A&=\frac1K\sum_{k=0}^{K-1}y(k)\tanh\Big(\frac{\hat Ay(k)}{\sigma^2}\Big) && \text{moltiplico per } \sigma^2/K
\end{aligned}
$$

**Interpretazione:** confrontando con la stima training-based, $\tanh(\hat Ay(k)/\sigma^2)$ prende il posto del simbolo $b(k)$: è una **decisione soffice**. Infatti, con simboli equiprobabili, $E[b(k)\mid y(k)]=\frac{e^{Ay/\sigma^2}-e^{-Ay/\sigma^2}}{e^{Ay/\sigma^2}+e^{-Ay/\sigma^2}}=\tanh(Ay/\sigma^2)$ (Bayes con le (4)–(5)).
**Caso limite:** ad alto SNR ($A|y|/\sigma^2\gg1$) $\tanh\to\text{sgn}(y)$ e $\hat A\approx\frac1K\sum_k|y(k)|$: la stima diventa decision-directed, con le decisioni $\text{sgn}(y(k))$ al posto dei simboli noti.
**Ipotesi:** simboli indipendenti ed equiprobabili, rumore gaussiano di varianza $\sigma^2$ **nota** (serve nella tanh: è la «PSD del disturbo» citata nelle conclusioni della slide 20).

![[grafico-l13-verosimiglianza-blind.png]]
*🧩 Grafico mio (script `output/grafici/genera_grafici_lezioni13_14.py`). A sinistra la miscela (7) di p. 30 con $A=1$, $\sigma^2=0.25$: due gaussiane di peso ½ centrate in $\pm A$. A destra la log-verosimiglianza di 200 campioni simulati in funzione dell'$A$ di prova: con questo SNR la curva blind e quella training hanno lo stesso massimo, e l'iterazione di punto fisso della tanh converge allo stesso $\hat A$.*

### Derivazione — Indipendenza e somma dei logaritmi · [[10 - Synchro_Kay_example.pdf#page=26|p. 26]]
Con campioni indipendenti $f(\mathbf y;A)=\prod_kf(y(k);A)$, e il logaritmo trasforma il prodotto in somma: $\log f(\mathbf y;A)=\sum_k\log f(y(k);A)$. Il logaritmo è crescente, quindi non sposta il massimo. Lo annotano gli appunti di p. 26.

### Derivazione — Verosimiglianza della segnalazione M-aria (8) · [[10 - Synchro_Kay_example.pdf#page=33|p. 33]]
**Fonte:** la (8) è data senza passaggi.
**Si parte da:** $H_k:\ y(t)=s_k(t)+n(t)$, rumore gaussiano complesso con varianza $\sigma^2$ per componente reale; ipotesi ausiliaria $H_0:\ y=n$ come nella [[ricevitore-ottimo-awgn|rivelazione]].

> 🧩 Derivazione mia.

$$
\begin{aligned}
f(y\mid H_k)&\propto\exp\Big(-\frac{1}{2\sigma^2}\lVert y-s_k\rVert^2\Big) && \text{sotto } H_k \text{ il rumore vale } y-s_k\\
\lvert y-s_k\rvert^2&=yy^\ast-y\,s_k^\ast-y^\ast s_k+s_ks_k^\ast && \lvert a\rvert^2=a\,a^\ast\\
&=\lvert y\rvert^2-2\,\text{Re}(y\,s_k^\ast)+\lvert s_k\rvert^2 && z+z^\ast=2\,\text{Re}(z)\text{ con } z=y\,s_k^\ast\\
\lVert y-s_k\rVert^2&=\lVert y\rVert^2-2\,\text{Re}\langle y,s_k\rangle+\lVert s_k\rVert^2 && \text{integro nel tempo, } \langle y,s_k\rangle=\textstyle\int y\,s_k^\ast\,dt\\
\Lambda_k&=\frac{f(y\mid H_k)}{f(y\mid H_0)}=\exp\Big[-\frac{1}{2\sigma^2}\big(\lVert y-s_k\rVert^2-\lVert y\rVert^2\big)\Big] && f(y\mid H_0)\propto e^{-\lVert y\rVert^2/(2\sigma^2)}\text{, costanti cancellate}\\
&=\exp\Big[\frac{1}{\sigma^2}\Big(\text{Re}\langle y,s_k\rangle-\frac12\lVert s_k\rVert^2\Big)\Big] && \text{raccolgo } -2
\end{aligned}
$$

**Sanity check:** nel caso reale binario, con $N_0=2\sigma^2$, il logaritmo dà $\frac{2}{N_0}\int ys\,dt-\frac{1}{N_0}\int s^2dt$, la (I.9) della rivelazione binaria.
**Ipotesi:** rumore gaussiano bianco complesso, circolare, indipendente dal segnale; segnali $s_k$ noti al ricevitore.
**Lettura:** $\arg\max_k\Lambda_k$ equivale a $\arg\min_k\lVert y-s_k\rVert$, cioè decisione a minima distanza; $\text{Re}\langle y,s_k\rangle$ è il correlatore, $-\frac12\lVert s_k\rVert^2$ la correzione per l'energia.

## Spiegazione · [[10 - Synchro_Kay_example.pdf#page=24|p. 24]], [[10 - Synchro_Kay_example.pdf#page=32|p. 32]]–[[10 - Synchro_Kay_example.pdf#page=33|p. 33]]

- **Rivelazione come stima.** La rivelazione ML della Lezione 9 è una stima ML in cui il parametro (il simbolo trasmesso) può assumere solo $M$ valori: la massimizzazione è un confronto tra $M$ numeri, fatto con un banco di correlatori. Nella stima il parametro è continuo e si massimizza annullando la derivata.
- **Training (DA) e blind (NDA).** Con il training la stima è semplice e robusta, ma una parte della trasmissione è occupata da simboli noti (perdita di risorse). La stima blind non spreca simboli ma richiede la statistica dei simboli e del rumore ed è più complessa: si risolve un'equazione trascendente (per esempio iterando $\hat A\leftarrow\frac1K\sum y\tanh(\hat Ay/\sigma^2)$).
- La modalità decision-directed sta in mezzo: usa le decisioni del demodulatore come se fossero simboli di training, il che funziona se le decisioni sono affidabili.

## Perché importa

Le stime di ampiezza, fase, ritardo e frequenza servono al ricevitore per riportarsi nelle ipotesi del ricevitore ottimo ([[ricevitore-ottimo-awgn]]): senza sincronizzazione la costellazione ricevuta è scalata e ruotata e le regioni di decisione sono sbagliate. Sono il cuore della [[sincronizzazione]].

## Connessioni

- [[rivelazione-map-ml]]: stessa funzione di verosimiglianza; la rivelazione è il caso discreto.
- [[sincronizzazione]]: applica la MLE alla fase (stimatore $\arg\langle y,s\rangle$).
- [[phase-locked-loop]]: realizza in modo iterativo la massimizzazione della log-verosimiglianza.
- [[probabilita-totale-e-bayes]]: la verosimiglianza blind è una probabilità totale.

## Fonti · [[10 - Synchro_Kay_example.pdf#page=14|p. 14]]–[[10 - Synchro_Kay_example.pdf#page=33|p. 33]]

- [[parameter-estimation-synchronization]]

_Aggiornato: 2026-12-23 — Rimandi ai PDF consolidati. Storico: 2026-11-25 — derivazione della verosimiglianza M-aria (8); 2026-11-16 — creazione da ingest Synchro_Kay_example (1).pdf (Lezione 13)_
