"""Icône de la zone de notification, dessinée avec Pillow (aucun fichier image à fournir)."""

from PIL import Image, ImageDraw

ACCENT = (37, 99, 235)
WHITE = (255, 255, 255)


def make_icon(size: int = 64) -> Image.Image:
    s = size / 64
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    # Poignée
    d.rounded_rectangle([22 * s, 8 * s, 42 * s, 22 * s], radius=4 * s, outline=ACCENT, width=round(5 * s))
    # Caisse
    d.rounded_rectangle([4 * s, 18 * s, 60 * s, 58 * s], radius=7 * s, fill=ACCENT)
    # Bande et fermoir
    d.rectangle([4 * s, 33 * s, 60 * s, 37 * s], fill=WHITE)
    d.rounded_rectangle([27 * s, 29 * s, 37 * s, 41 * s], radius=2 * s, fill=WHITE)
    return img
