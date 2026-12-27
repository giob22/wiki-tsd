---
tipo: concetto
importanza_esame: alta
prerequisiti: ["principi-di-modulazione", "spazio-dei-segnali", "upconversion-e-downconversion", "densita-spettrale-di-potenza"]
fonti_pdf: ["07 - Modulazione.pdf#page=23", "07 - Modulazione.pdf#page=26", "07 - Modulazione.pdf#page=28", "07 - Modulazione.pdf#page=30", "07 - Modulazione.pdf#page=31", "07 - Modulazione.pdf#page=33", "07 - Modulazione.pdf#page=34", "07 - Modulazione.pdf#page=36"]
---

# Modulazione lineare

## Definizione · [[07 - Modulazione.pdf#page=23|p. 23]]

Una modulazione è **lineare** quando l'inviluppo complesso trasmesso è una somma di copie traslate di un unico impulso, pesate dai simboli:

$$s(t)=\sum_{k=-\infty}^{+\infty}\xi_k\,g_{TX}(t-kT)$$

$\xi_k$ sono i simboli (valori di una **costellazione**, inviati a rate $1/T$), $g_{TX}(t)$ è un impulso deterministico in banda base. Nei codici di linea di questa lezione il segnale è reale. Per una trasmissione passa-banda, l'inviluppo può usare simboli reali (per esempio BPSK) oppure complessi con due coordinate I/Q (per esempio QPSK e 16-QAM).

## Formule · [[07 - Modulazione.pdf#page=28|p. 28]]–[[07 - Modulazione.pdf#page=36|p. 36]]

| Formula | Significato |
|---|---|
| $\xi_k=(-1)^{b_k}$, $g_{TX}=A\,\text{rect}\big(\frac{t-0.5T}{T}\big)$ | NRZ ($R_b=R_s=1/T$) |
| $g_{TX}=A\,\text{rect}\big(\frac{t-0.25T}{0.5T}\big)$ | RZ |
| $s_c=\sum_k\text{Re}(\xi_k)g_{TX}(t-kT)$, $s_s=\sum_k\text{Im}(\xi_k)g_{TX}(t-kT)$ | componenti I/Q, eq. (1)–(2) |
| $\xi_k=e^{j\Phi_k}$, $\Phi_k\in\{\frac{2\pi}{M}(i-1)+\Phi\}$ | PSK (modulo costante) |
| $a_i=(2i-1-M)\frac d2$ | PAM, livelli equispaziati |
| $S_{ss}(f)=\frac{E[\lvert\xi_k\rvert^2]}{T}\lvert G_{TX}(f)\rvert^2$ | PSD con simboli i.i.d. a media nulla |

> 🧮 Formula chiave: $s(t)=\sum_k\xi_kg_{TX}(t-kT)$ e $S_{ss}(f)=\dfrac{E[\lvert\xi_k\rvert^2]}{T}\lvert G_{TX}(f)\rvert^2$.

Simboli: $T$ [s] periodo di simbolo; $A$ ampiezza; $d$ distanza tra livelli PAM; $G_{TX}(f)$ trasformata dell'impulso; $\Phi$ fase costante arbitraria.

## Derivazioni

### Derivazione — PSD di un segnale modulato linearmente · [[07 - Modulazione.pdf#page=36|p. 36]]
**Fonte:** la slide 20 dà il risultato («it can be proven»); gli appunti ricordano $E[\xi_k\xi_{k-m}^\ast]=\sigma_\xi^2\delta(m)+\lvert\mu_\xi\rvert^2$. Il calcolo è lo stesso dell'esempio della Lezione 6 ([[calcolo-densita-spettrale]]).

> 🧩 Si calcola prima l'autocorrelazione all'istante $t$ e poi la si media su un periodo. La stessa media si ottiene introducendo un ritardo iniziale uniforme e indipendente.

$$
\begin{aligned}
R_s(t,\tau)&=E[s(t+\tau)s^*(t)]\\
&=\sum_n\sum_m E[\xi_n\xi_m^*]g_{TX}(t+\tau-nT)g_{TX}^*(t-mT)\\
&=\sigma_\xi^2\sum_n g_{TX}(t+\tau-nT)g_{TX}^*(t-nT)\\
\overline R_s(\tau)&=\frac{1}{T}\int_0^T R_s(t,\tau)\,dt
=\frac{\sigma_\xi^2}{T}\int_{-\infty}^{+\infty} g_{TX}(u+\tau)g_{TX}^*(u)\,du\\
&=\frac{\sigma_\xi^2}{T}(g_{TX}\ast\widetilde g_{TX})(\tau),\qquad \widetilde g_{TX}(t)=g_{TX}^*(-t)\\
S_{ss}(f)&=\frac{E[\lvert\xi\rvert^2]}{T}\,\lvert G_{TX}(f)\rvert^2 && \text{Wiener-Khinchin}
\end{aligned}
$$

Gli impulsi sono deterministici e si possono portare fuori dal valore atteso. Per $n\ne m$, indipendenza e media nulla fanno annullare $E[\xi_n\xi_m^*]$. Per $n=m$ resta $\sigma_\xi^2=E[|\xi_k|^2]$. Con somme infinite si può partire da somme finite e passare al limite in media quadratica se $\sum_n|g_{TX}(t-nT)|^2$ è finita agli istanti considerati. La somma residua è periodica in $t$, perché uno spostamento di $T$ cambia soltanto l'indice. Nella media, il cambio di variabile $u=t-nT$ dà intervalli che ricoprono tutto l'asse. Se l'impulso ha energia finita, l'integrando in $u$ è assolutamente integrabile per Cauchy–Schwarz.

**Esempio.** Per un rettangolo unitario centrato nell'origine, $G_{TX}(f)=T\,\mathrm{sinc}(fT)$. Traslarlo nel tempo cambia solo la fase di $G_{TX}$. La PSD media vale $\sigma_\xi^2 T\,\mathrm{sinc}^2(fT)$ in entrambi i casi. I primi zeri sono a $f=\pm1/T$.
**Ipotesi:** simboli i.i.d. a **media nulla**; con media non nulla si aggiungono righe spettrali.

### Derivazione — Componenti I/Q della PSK · [[07 - Modulazione.pdf#page=30|p. 30]]–[[07 - Modulazione.pdf#page=31|p. 31]]
**Fonte:** eq. (1)–(4).

$$
\begin{aligned}
A\,\xi_k&=A\,e^{j\Phi_k}=A\cos\Phi_k+jA\sin\Phi_k && \text{Eulero; } \xi_k=e^{j\Phi_k}\text{ ha modulo 1, } A \text{ è il fattore d'ampiezza}\\
s_c(t)&=\sum_k\text{Re}(A\,\xi_k)\,g_{TX}(t-kT)=A\sum_k\cos(\Phi_k)\,g_{TX}(t-kT) && \text{(1) con i simboli scalati di } A\text{: è la (3)}\\
s_s(t)&=\sum_k\text{Im}(A\,\xi_k)\,g_{TX}(t-kT)=A\sum_k\sin(\Phi_k)\,g_{TX}(t-kT) && \text{(2): è la (4)}
\end{aligned}
$$

### Derivazione — Livelli PAM · [[07 - Modulazione.pdf#page=34|p. 34]]
**Fonte:** slide 18.

$$
a_i=(2i-1-M)\frac d2:\qquad M=4,\ d=2:\ a_1=-3,\ a_2=-1,\ a_3=1,\ a_4=3
$$

Livelli adiacenti distano $a_{i+1}-a_i=d$; i livelli sono simmetrici attorno a 0 (baricentro nell'origine, quindi energia minima per la distanza data).

## Spiegazione · [[07 - Modulazione.pdf#page=24|p. 24]]–[[07 - Modulazione.pdf#page=25|p. 25]], [[07 - Modulazione.pdf#page=27|p. 27]], [[07 - Modulazione.pdf#page=32|p. 32]]

Nella modulazione lineare il segnale è costruito come un treno di impulsi tutti uguali, ciascuno moltiplicato per il simbolo del suo intervallo. Due scelte lo definiscono: l'**impulso** $g_{TX}$, che fissa la forma dello spettro, e la **costellazione**, che fissa dove stanno i simboli.

**Banda base reale.** Se il canale è in banda base (cavo, bus), il segnale va trasmesso così com'è e deve essere reale: i simboli sono numeri reali e le costellazioni sono **unidimensionali**. NRZ e RZ usano due livelli $\pm A$ (multipli di un'unica forma d'onda); la PAM ne usa $M$.

**Banda passante.** L'upconverter combina le componenti in fase e in quadratura dell'inviluppo in un unico segnale reale. Con l'impulso $g_{TX}$ reale, la parte reale del simbolo pesa l'impulso sul ramo del coseno, mentre la parte immaginaria lo pesa sul ramo del seno.
- **PSK**: tutti i punti su un cerchio, informazione solo nella fase. Il modulo costante è comodo, ma aumentando $M$ i punti si affollano sul cerchio e si avvicinano.
- **QAM**: punti su una griglia, varia sia il modulo sia la fase; a parità di energia separa meglio i punti per $M$ grande.
- **Mapping di Gray**: a simboli adiacenti si danno parole di bit che differiscono per un solo bit; così l'errore più probabile (confondere un simbolo con un vicino) costa un bit solo.

**Spettro.** Con simboli i.i.d. a media nulla, la PSD ha la forma di $\lvert G_{TX}(f)\rvert^2$: la costellazione cambia solo il livello $E[\lvert\xi\rvert^2]$. Per controllare la banda si lavora sull'impulso. La banda di un processo si legge sulla sua PSD; per l'inviluppo complesso si usa la banda bilatera, uguale alla banda monolatera del segnale passa-banda.

> 🎯 Esame: forma generale della modulazione lineare, NRZ/RZ, I/Q in banda passante, PSK, QAM, PAM con i livelli e il mapping di Gray, PSD di un segnale modulato linearmente e da cosa dipende.

## Perché importa

È la famiglia di modulazioni più usata: tutte le prestazioni calcolate nelle lezioni successive (probabilità d'errore di PAM, QPSK, 16-QAM) e la tabella delle efficienze di [[parametri-globali-modulazioni]] riguardano costellazioni di questo tipo.

## Connessioni

- [[principi-di-modulazione]] — mapper, baud rate, compromesso potenza-banda.
- [[spazio-dei-segnali]] — PAM unidimensionale, PSK/QAM bidimensionali.
- [[upconversion-e-downconversion]] — lo schema che porta $s_c$, $s_s$ in banda passante.
- [[densita-spettrale-di-potenza]], [[calcolo-densita-spettrale]] — la PSD di un segnale modulato linearmente.
- [[modulazione-ortogonale]] — l'alternativa non lineare (FSK).
- [[probabilita-errore-m-aria]] — prestazioni di QPSK e 16-QAM.

## Fonti · [[07 - Modulazione.pdf#page=23|p. 23]]–[[07 - Modulazione.pdf#page=37|p. 37]]

[[principles-of-modulation]] — Modulazione.pdf, slide 11–21 e appunti.

_Aggiornato: 2026-12-23 — Rimandi ai PDF consolidati. Storico: 2026-11-19 — derivazione I/Q della PSK resa coerente con la slide ($\xi_k=e^{j\Phi_k}$ di modulo 1 e fattore $A$ separato); 2026-11-16 — creazione da ingest Modulazione.pdf_
