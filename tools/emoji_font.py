"""The outline emoji font the trolley symbol needs, fetched once at a pinned revision and checked by hash.

The pinned engine ships no emoji font, and OpenSCAD can only extrude an outline glyph, so the trolley
is drawn from Noto Emoji (SIL Open Font Licence, https://github.com/google/fonts/tree/main/ofl/notoemoji).
MakerWorld lists the same family as "Noto Emoji". The file is never committed.
"""

import hashlib
import urllib.request
from pathlib import Path

REVISION = "b979dba422e445492b0eb9951ac52ee0b4d648c3"
URL = f"https://raw.githubusercontent.com/google/fonts/{REVISION}/ofl/notoemoji/NotoEmoji%5Bwght%5D.ttf"
SHA256 = "de6c18832938afc99caf132b39d6a30a19bac7f2e812e28db2535b4608d27551"
FAMILY = "Noto Emoji"
CACHE = Path.home() / ".cache" / "trolley-coin-generator" / "NotoEmoji.ttf"


def fetch(destination: Path = CACHE) -> Path:
    """Return the font file, downloading it to `destination` when it is not already there.

    Raises if the bytes do not match `SHA256`, so a changed upstream file can never alter the output silently.
    """
    if not destination.exists():
        destination.parent.mkdir(parents=True, exist_ok=True)
        with urllib.request.urlopen(URL, timeout=60) as response:  # noqa: S310 - fixed https URL
            destination.write_bytes(response.read())
    digest = hashlib.sha256(destination.read_bytes()).hexdigest()
    if digest != SHA256:
        destination.unlink()
        raise RuntimeError(f"{FAMILY} font has hash {digest}, expected {SHA256}")
    return destination
