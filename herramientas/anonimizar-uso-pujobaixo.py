import sys
# Anonimiza la foto de uso de Pujo Baixo: «usuario real 1» → «Marta R.» y «usuario real 2» → «Jordi P.», con sus avatares.
# Uso: python3 herramientas/anonimizar-uso-pujobaixo.py originales/pb-uso-app.png salida.png fuente-PlusJakartaSans.ttf
# (la fuente es Plus Jakarta Sans, la de pujobaixo.cat: github.com/google/fonts/tree/main/ofl/plusjakartasans)
from PIL import Image, ImageDraw, ImageFont, ImageFilter
SRC, OUT, FONT = sys.argv[1], sys.argv[2], sys.argv[3]
im = Image.open(SRC).convert('RGB')
W, H = im.size

def inside(poly, x, y):
    c = False; n = len(poly)
    for i in range(n):
        x1, y1 = poly[i]; x2, y2 = poly[(i+1) % n]
        if (y1 > y) != (y2 > y) and x < (x2-x1)*(y-y1)/(y2-y1)+x1: c = not c
    return c

def erase(poly, xl, xr):
    """Rellena el polígono interpolando, fila a fila, el fondo de los lados (xl, xr)."""
    px = im.load(); ys = [p[1] for p in poly]
    for y in range(int(min(ys)), int(max(ys))+1):
        a = [sum(px[xl-d, y][k] for d in range(3))/3 for k in range(3)]
        b = [sum(px[xr+d, y][k] for d in range(3))/3 for k in range(3)]
        for x in range(xl, xr+1):
            if inside(poly, x+.5, y+.5):
                t = (x-xl)/(xr-xl)
                px[x, y] = tuple(int(a[k]+(b[k]-a[k])*t) for k in range(3))

def font(size, wght):
    f = ImageFont.truetype(FONT, size)
    try: f.set_variation_by_axes([wght])
    except Exception: pass
    return f

def stamp(layer_fn, x, y, angle, blur):
    ix, iy = int(x), int(y); fx, fy = x-ix, y-iy
    """Dibuja a 4x, gira, reduce y pega con un leve desenfoque (como el resto de la foto)."""
    K = 4; big = Image.new('RGBA', (400*K, 120*K), (0,0,0,0))
    layer_fn(ImageDraw.Draw(big), K, fx, fy)
    big = big.rotate(-angle, resample=Image.BICUBIC, center=(0,0), translate=(0,0))
    small = big.resize((400, 120), Image.LANCZOS).filter(ImageFilter.GaussianBlur(blur))
    im.paste(small, (ix, iy), small)

def text(s, x, y, size, color, angle, blur=.45, wght=650, tight=0):
    """tight: px que se acerca el punto final a la letra anterior («P.» queda abierto en esta fuente)."""
    f = font(round(size*4), wght)
    def lay(d, K, fx, fy):
        body, dot = (s[:-1], s[-1]) if tight and s.endswith('.') else (s, '')
        d.text((fx*K, fy*K), body, font=f, fill=color)
        if dot: d.text((fx*K + f.getlength(body) - tight*K, fy*K), dot, font=f, fill=color)
    stamp(lay, x, y, angle, blur)

def avatar(cx, cy, r, color, letter, angle, blur=.5):
    px = im.load()
    # el fondo de la tarjeta bajo el avatar, a partir del anillo exterior
    def lay(d, K):
        R = r*K; d.ellipse((60*K-R, 60*K-R, 60*K+R, 60*K+R), fill=color)
        f = font(int(r*1.05*K), 700); bb = d.textbbox((0, 0), letter, font=f)
        d.text((60*K-(bb[0]+bb[2])/2, 60*K-(bb[1]+bb[3])/2), letter, font=f, fill=(255, 255, 255))
    K = 4; big = Image.new('RGBA', (120*K, 120*K), (0,0,0,0)); lay(ImageDraw.Draw(big), K)
    big = big.rotate(-angle, resample=Image.BICUBIC)
    small = big.resize((120, 120), Image.LANCZOS).filter(ImageFilter.GaussianBlur(blur))
    im.paste(small, (int(cx-60), int(cy-60)), small)

INK = (34, 31, 33)
# usuario real 1 → Marta R.
erase([(584,486),(644,491),(644,507),(584,503)], 581, 647)
avatar(559, 501, 15.0, (79,138,110), 'M', 5)
text('Marta R.', 586, 488.5, 13.4, INK, 5.2)
# usuario real 2 → Jordi P.
erase([(527,822),(575,827),(575,842),(527,839)], 524, 576)
avatar(501.5, 834.4, 15.2, (196,106,45), 'J', 6)
text('Jordi P.', 529, 824.5, 13.2, INK, 6.0, tight=1.6)
im.save(OUT)
