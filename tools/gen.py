"""Genera gli asset della watchface "Pip-Boy" (450x450, Watch Face Format v2).

La grafica fissa è disegnata in BIANCO con la luminosità nell'alpha:
sull'orologio viene colorata con tintColor (colore scelto dall'editor).

bg.png       -> linee di scansione, cornice delle schede, divisori, icone fisse
preview.png  -> anteprima in verde con valori di esempio

Uso: python3 tools/gen.py app/src/main/res/drawable app/src/main/res/font
"""
import os, sys
from PIL import Image, ImageDraw, ImageFont

OUT = sys.argv[1] if len(sys.argv) > 1 else "out"
FONTS = sys.argv[2] if len(sys.argv) > 2 else "app/src/main/res/font"
os.makedirs(OUT, exist_ok=True)

S = 4
W = 450
GREEN = (0x14, 0xFF, 0x5A)


def P(v):
    return int(round(v * S))


def A(a):
    return (255, 255, 255, a)


BRIGHT, DIM = A(255), A(150)


def bg():
    im = Image.new("RGBA", (P(W), P(W)), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    # linee di scansione (ritagliate dal cerchio dopo)
    for y in range(0, W, 4):
        d.rectangle([0, P(y), P(W), P(y + 1)], fill=A(16))
    # schede in alto: riquadro sulla scheda centrale + linea con le "zampe"
    d.rectangle([P(186), P(62), P(264), P(86)], outline=BRIGHT, width=P(1.5))
    d.line([(P(82), P(94)), (P(186), P(94))], fill=BRIGHT, width=P(1.5))
    d.line([(P(264), P(94)), (P(368), P(94))], fill=BRIGHT, width=P(1.5))
    d.line([(P(82), P(94)), (P(82), P(102))], fill=BRIGHT, width=P(1.5))
    d.line([(P(368), P(94)), (P(368), P(102))], fill=BRIGHT, width=P(1.5))
    d.line([(P(186), P(86)), (P(186), P(94))], fill=BRIGHT, width=P(1.5))
    d.line([(P(264), P(86)), (P(264), P(94))], fill=BRIGHT, width=P(1.5))
    # contorni degli 8 segmenti batteria (si riempiono dal codice)
    for i in range(8):
        x = 100 + i * 13
        d.rectangle([P(x), P(265), P(x + 10), P(277)], outline=DIM, width=P(1))
    # cornice barra passi
    d.rectangle([P(300), P(266), P(400), P(276)], outline=BRIGHT, width=P(1))
    # divisore tratteggiato
    x = 70
    while x < 380:
        d.line([(P(x), P(330)), (P(x + 3), P(330))], fill=DIM, width=P(1))
        x += 7
    # linea ECG
    pts = [(82, 368), (112, 368), (119, 353), (127, 384), (134, 345), (141, 368), (172, 368)]
    d.line([(P(a), P(b)) for a, b in pts], fill=BRIGHT, width=P(2), joint="curve")
    # icona "strada" per la distanza
    for x0 in (262, 276, 290):
        d.line([(P(x0), P(375)), (P(x0 + 7), P(355))], fill=DIM, width=P(2))
    # barra in basso
    d.rectangle([P(160), P(420), P(290), P(423)], fill=A(130))
    # ritaglio circolare
    mask = Image.new("L", im.size, 0)
    ImageDraw.Draw(mask).ellipse([0, 0, P(W) - 1, P(W) - 1], fill=255)
    a = Image.composite(im.getchannel("A"), Image.new("L", im.size, 0), mask)
    im.putalpha(a)
    return im.resize((W, W), Image.LANCZOS)


def preview(base):
    """Anteprima: sfondo nero, grafica tinta di verde, testi di esempio."""
    im = Image.new("RGBA", (W, W), (0, 0, 0, 255))
    tint = Image.new("RGBA", (W, W), GREEN + (255,))
    tint.putalpha(base.getchannel("A"))
    im.alpha_composite(tint)
    d = ImageDraw.Draw(im)
    fb = lambda s: ImageFont.truetype(os.path.join(FONTS, "dejavu_mono_bold.ttf"), s)
    fr = lambda s: ImageFont.truetype(os.path.join(FONTS, "dejavu_mono.ttf"), s)
    g, gd = GREEN + (255,), GREEN + (150,)
    ov = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    o = ImageDraw.Draw(ov)
    o.text((140, 74), "STATO", font=fr(13), fill=gd, anchor="mm")
    o.text((225, 74), "SALUTE", font=fb(13), fill=g, anchor="mm")
    o.text((313, 74), "DATI", font=fr(13), fill=gd, anchor="mm")
    o.text((215, 168), "20:24", font=fb(78), fill=g, anchor="mm")
    o.text((378, 180), "36", font=fb(24), fill=gd, anchor="mm")
    o.text((225, 222), "VEN 27 NOV 2026", font=fb(17), fill=g, anchor="mm")
    o.text((62, 271), "BAT", font=fb(13), fill=g, anchor="lm")
    for i in range(6):
        x = 100 + i * 13
        o.rectangle([x, 265, x + 10, 277], fill=g)
    o.text((62, 293), "78%", font=fr(13), fill=gd, anchor="lm")
    o.text((250, 271), "PASSI", font=fb(13), fill=g, anchor="lm")
    o.rectangle([302, 268, 302 + 96 * 0.64, 274], fill=g)
    o.text((250, 293), "6412 / 10000", font=fr(13), fill=gd, anchor="lm")
    o.text((180, 366), "72", font=fb(22), fill=g, anchor="lm")
    o.text((212, 368), "BPM", font=fr(11), fill=gd, anchor="lm")
    o.text((305, 366), "4,8", font=fb(22), fill=g, anchor="lm")
    o.text((352, 368), "KM", font=fr(11), fill=gd, anchor="lm")
    o.text((225, 402), "> SISTEMA OPERATIVO_", font=fr(12), fill=gd, anchor="mm")
    im.alpha_composite(ov)
    return im.convert("RGB")


b = bg()
b.save(os.path.join(OUT, "bg.png"))
preview(b).save(os.path.join(OUT, "preview.png"))
print("ok")
