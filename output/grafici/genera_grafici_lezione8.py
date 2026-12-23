"""Confronta banda e potenza negli spettri PAM a impulsi rettangolari."""

from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont


def spettro_pam(frequenza_khz, periodo_ms, potenza_mw):
    """Densità bilatera in mW/kHz per simboli i.i.d. a media nulla."""
    return potenza_mw * periodo_ms * np.sinc(frequenza_khz * periodo_ms) ** 2


def disegna_confronto(destinazione):
    immagine = Image.new("RGB", (1536, 575), "#ffffff")
    disegno = ImageDraw.Draw(immagine)
    titolo = ImageFont.truetype("DejaVuSans-Bold.ttf", 32)
    sottotitolo = ImageFont.truetype("DejaVuSans-Bold.ttf", 25)
    testo = ImageFont.truetype("DejaVuSans.ttf", 20)
    unita = ImageFont.truetype("DejaVuSans.ttf", 17)
    inchiostro = "#172639"
    blu, verde = "#175dba", "#0f766e"
    frequenze = np.linspace(-2, 2, 1201)

    disegno.text((768, 37), "Banda e potenza nello spettro PAM", font=titolo,
                 fill=inchiostro, anchor="mm")
    pannelli = [
        ("Stessa banda, potenza diversa", (1, 2), (1, 1)),
        ("Stessa potenza, banda diversa", (1, 1), (1, 3)),
    ]
    for indice, (titolo_pannello, potenze, periodi) in enumerate(pannelli):
        sinistra = 95 + indice * 768
        destra = sinistra + 605
        alto, basso = 207, 463
        centro = (sinistra + destra) / 2

        def x(frequenza):
            return centro + frequenza * (destra - sinistra) / 4

        def y(densita):
            return basso - densita * (basso - alto) / 3.2

        disegno.text((centro, 100), titolo_pannello, font=sottotitolo,
                     fill=inchiostro, anchor="mm")
        disegno.text((sinistra, 183), "Densità spettrale (mW/kHz)", font=unita,
                     fill=inchiostro, anchor="lm")
        serie = [
            (potenze[0], periodi[0], blu, "#d8e8f9"),
            (potenze[1], periodi[1], verde, "#c2e6df"),
        ]
        curve = []
        for numero, (potenza, periodo, colore, sfondo) in enumerate(serie):
            legenda_x = sinistra + 30 + numero * 280
            disegno.line((legenda_x, 142, legenda_x + 28, 142), fill=colore, width=4)
            disegno.text((legenda_x + 38, 142), f"P = {potenza} mW, T = {periodo} ms",
                         font=unita, fill=inchiostro, anchor="lm")
            densita = spettro_pam(frequenze, periodo, potenza)
            punti = [(x(f), y(s)) for f, s in zip(frequenze, densita)]
            curve.append((punti, colore, sfondo))

        for punti, _, sfondo in reversed(curve):
            disegno.polygon([(sinistra, basso), *punti, (destra, basso)], fill=sfondo)
        for livello in range(4):
            quota = y(livello)
            disegno.line((sinistra, quota, destra, quota), fill="#d5dfe8", width=1)
            disegno.text((sinistra - 15, quota), str(livello), font=unita,
                         fill=inchiostro, anchor="rm")
        for frequenza in range(-2, 3):
            posizione = x(frequenza)
            disegno.line((posizione, basso, posizione, basso + 7), fill=inchiostro, width=2)
            disegno.text((posizione, basso + 13), str(frequenza), font=unita,
                         fill=inchiostro, anchor="mt")
        disegno.line((sinistra, alto, sinistra, basso, destra, basso),
                     fill=inchiostro, width=2)
        for punti, colore, _ in reversed(curve):
            disegno.line(punti, fill=colore, width=4)
        for zero, colore in zip((1 / periodi[0], 1 / periodi[1]), (blu, verde)):
            for frequenza in (-zero, zero):
                posizione = x(frequenza)
                disegno.ellipse((posizione - 4, basso - 4, posizione + 4, basso + 4),
                                fill=colore)
        disegno.text((centro, 535), "Frequenza (kHz)", font=testo,
                     fill=inchiostro, anchor="mm")

    immagine.save(destinazione, optimize=True)


if __name__ == "__main__":
    disegna_confronto(Path(__file__).with_name("grafico-l8-banda-potenza.png"))
