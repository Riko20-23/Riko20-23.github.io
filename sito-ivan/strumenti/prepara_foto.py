"""Ridimensiona le foto per il web e rimuove i metadati (compresa la posizione GPS).

Uso:  pip install pillow
      python strumenti/prepara_foto.py CARTELLA_ORIGINALI
Le copie finiscono in assets/foto/ ; gli originali non vengono toccati.
"""
import sys
from pathlib import Path
from PIL import Image, ImageCms, ImageOps
import io

LATO_MAX, QUALITA = 2000, 82

def prepara(origine: Path, destinazione: Path) -> None:
    with Image.open(origine) as originale:
        img = ImageOps.exif_transpose(originale)
        profilo = originale.info.get("icc_profile")
        if profilo:  # converte in sRGB (es. foto iPhone in Display P3)
            img = ImageCms.profileToProfile(
                img.convert("RGB"), ImageCms.ImageCmsProfile(io.BytesIO(profilo)),
                ImageCms.createProfile("sRGB"), outputMode="RGB")
        else:
            img = img.convert("RGB")
        img.thumbnail((LATO_MAX, LATO_MAX))
        pulita = Image.new("RGB", img.size)  # immagine nuova: nessun metadato
        pulita.paste(img)
        pulita.save(destinazione, "JPEG", quality=QUALITA, optimize=True)

def main() -> None:
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    uscita = Path(__file__).resolve().parent.parent / "assets" / "foto"
    for f in sorted(Path(sys.argv[1]).iterdir()):
        if f.suffix.lower() not in {".jpg", ".jpeg", ".png"}:
            continue
        dest = uscita / (f.stem.lower().replace(" ", "-") + ".jpg")
        if dest.exists():
            print(f"saltata (esiste già): {dest.name}")
            continue
        prepara(f, dest)
        print(f"{f.name} -> {dest.name}")

if __name__ == "__main__":
    main()
