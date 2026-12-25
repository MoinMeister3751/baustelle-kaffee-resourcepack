import json, os, zipfile, random
from PIL import Image
random.seed(1)
R = "pack"
A = R + "/assets/minecraft"
def w(p, d):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    json.dump(d, open(p, "w"), indent=1)
def img(p, im):
    os.makedirs(os.path.dirname(p), exist_ok=True); im.save(p)
def noise(c, v=12):
    return tuple(max(0, min(255, x + random.randint(-v, v))) for x in c[:3]) + (255,)
def fill(c, size=16, v=10):
    im = Image.new("RGBA", (size, size))
    for x in range(size):
        for y in range(size): im.putpixel((x, y), noise(c, v))
    return im

w(R + "/pack.mcmeta", {"pack": {"min_format": 97, "max_format": 200,
  "description": "§6Baustelle & Kaffee §7- Tasse, Klemmbrett, Bauhelm"}})

# ---------- Texturen ----------
T = A + "/textures/item/"
mug = fill((235, 235, 230), v=6)
for x in range(16):
    for y in (5, 6): mug.putpixel((x, y), noise((200, 40, 40), 8))  # roter Streifen
img(T + "kaffee_tasse.png", mug)
cof = fill((92, 55, 30), v=10)
for (x, y) in [(5, 6), (6, 6), (9, 8), (10, 9), (7, 10)]: cof.putpixel((x, y), (190, 150, 110, 255))
img(T + "kaffee_inhalt.png", cof)
wood = fill((150, 105, 60), v=8)
for y in range(0, 16, 4):
    for x in range(16): wood.putpixel((x, y), noise((120, 80, 45), 6))
img(T + "klemmbrett_holz.png", wood)
pap = fill((245, 245, 238), v=4)
for y in range(3, 16, 2):
    for x in range(2, 14): pap.putpixel((x, y), (120, 140, 200, 255))
for x in range(2, 9): pap.putpixel((x, 1), (40, 40, 40, 255))
img(T + "klemmbrett_papier.png", pap)
img(T + "klemmbrett_clip.png", fill((175, 180, 190), v=12))

# Helm-Icon (gelber Bauhelm)
ic = Image.new("RGBA", (16, 16))
Y, Yd, Yl = (250, 200, 20), (200, 150, 10), (255, 235, 110)
for y in range(4, 12):
    half = [3, 5, 6, 6, 7, 7, 7, 7][y - 4]
    for x in range(8 - half, 8 + half):
        c = Yl if (x - (8 - half) < 2 and y < 8) else Y
        if x in (7, 8): c = Yd  # Mittelgrat
        ic.putpixel((x, y), noise(c, 6))
for x in range(0, 16): ic.putpixel((x, 12), noise(Yd, 6)); 
for x in range(1, 15): ic.putpixel((x, 13), noise((170, 125, 5), 6))
img(T + "golden_helmet.png", ic)

# Getragener Helm: komplette Gold-Ruestungs-Textur (64x32)
arm = Image.new("RGBA", (64, 32))
G = (240, 195, 60)
for x in range(64):
    for y in range(16, 32): arm.putpixel((x, y), noise(G, 15))
def P(x, y, c): arm.putpixel((x, y), noise(c, 6))
for x in range(8, 16):            # oben
    for y in range(0, 8): P(x, y, Yd if x in (11, 12) else Y)
for x in range(16, 24):           # unten (nicht sichtbar)
    for y in range(0, 8): P(x, y, Yd)
for fx in (0, 8, 16, 24):         # Seiten: vorne, links, rechts, hinten
    for x in range(fx, fx + 8):
        for y in range(8, 16):
            r = y - 8
            if r < 3: P(x, y, Yd if (fx == 8 and x in (11, 12)) else Y)
            elif r == 3: P(x, y, (170, 125, 5))   # Krempe
            elif fx != 8 and r < 6: P(x, y, (60, 60, 60))  # Kinnriemen-Seiten
img(A + "/textures/entity/equipment/humanoid/gold.png", arm)

# ---------- Modelle ----------
def face(tex, uv=None): return {"texture": tex}
def box(f, t, tex, top=None, uvs=None):
    fs = {d: face(tex, uvs or (0, 0, 16, 16)) for d in ("north", "south", "east", "west", "down")}
    fs["up"] = face(top or tex)
    return {"from": f, "to": t, "faces": fs}

mug_el = [
  box([5, 0, 5], [11, 1, 11], "#m"),
  box([5, 1, 5], [11, 9, 6], "#m"), box([5, 1, 10], [11, 9, 11], "#m"),
  box([5, 1, 6], [6, 9, 10], "#m"), box([10, 1, 6], [11, 9, 10], "#m"),
  box([6, 1, 6], [10, 7.5, 10], "#c"),
  box([11, 2, 7.5], [13, 3, 8.5], "#m"), box([12, 3, 7.5], [13, 7, 8.5], "#m"),
  box([11, 7, 7.5], [13, 8, 8.5], "#m"),
]
held = {"thirdperson_righthand": {"rotation": [0, 45, 0], "translation": [0, 2, 1], "scale": [0.55] * 3},
  "thirdperson_lefthand": {"rotation": [0, 45, 0], "translation": [0, 2, 1], "scale": [0.55] * 3},
  "firstperson_righthand": {"rotation": [0, 45, 0], "translation": [1, 2, 0], "scale": [0.4] * 3},
  "firstperson_lefthand": {"rotation": [0, 45, 0], "translation": [1, 2, 0], "scale": [0.4] * 3},
  "ground": {"translation": [0, 3, 0], "scale": [0.5] * 3},
  "fixed": {"scale": [0.8] * 3}}
w(A + "/models/item/honey_bottle.json", {"textures": {"m": "item/kaffee_tasse", "c": "item/kaffee_inhalt",
  "particle": "item/kaffee_tasse"}, "elements": mug_el,
  "display": dict(held, gui={"rotation": [30, 225, 0], "translation": [0, 1, 0], "scale": [1.1] * 3})})

clip_el = [
  box([3, 0, 7.5], [13, 15, 8.5], "#w"),
  {"from": [4, 1, 8.5], "to": [12, 12.5, 8.6], "faces": {"south": face("#p"), "north": face("#p")}},
  {"from": [4, 1, 7.4], "to": [12, 12.5, 7.5], "faces": {"north": face("#p"), "south": face("#p")}},
  box([6, 12.5, 7.2], [10, 14.5, 8.8], "#k"),
  box([7, 14.5, 7.6], [9, 15.5, 8.4], "#k"),
]
w(A + "/models/item/writable_book.json", {"textures": {"w": "item/klemmbrett_holz", "p": "item/klemmbrett_papier",
  "k": "item/klemmbrett_clip", "particle": "item/klemmbrett_holz"}, "elements": clip_el,
  "display": dict(held, gui={"rotation": [0, 180, 0], "scale": [1.0] * 3},
                  firstperson_righthand={"rotation": [-10, 160, 10], "translation": [0, 3, 0], "scale": [0.5] * 3},
                  firstperson_lefthand={"rotation": [-10, 200, -10], "translation": [0, 3, 0], "scale": [0.5] * 3},
                  thirdperson_righthand={"rotation": [0, 90, 0], "translation": [0, 2, 1], "scale": [0.5] * 3},
                  thirdperson_lefthand={"rotation": [0, 90, 0], "translation": [0, 2, 1], "scale": [0.5] * 3},
                  fixed={"rotation": [0, 180, 0], "scale": [1.0] * 3})})

z = zipfile.ZipFile("Baustelle_und_Kaffee.zip", "w", zipfile.ZIP_DEFLATED)
for root, _, files in os.walk(R):
    for f in files:
        p = os.path.join(root, f); z.write(p, os.path.relpath(p, R))
z.close(); print("ok")
