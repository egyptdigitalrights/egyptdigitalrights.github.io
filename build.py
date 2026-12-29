import io
from pathlib import Path
import sys
from urllib.request import urlopen

from PIL import Image

from eidf.indexnow import ping
from eidf.render import build

# The study picture was overwritten with an empty file; its original is still in the repository history.
THUMBNAIL = Path("content/research/Conservative-Networks-and-Institutional-Influence-in-Egypt/img.png")
ORIGINAL = ("https://raw.githubusercontent.com/egyptdigitalrights/egyptdigitalrights.github.io/"
            "2c7e166e9e1a76388f036ca4c9d7efd6640f3aec/content/research/Egyptian%20Heritage%20Editorial%20Collage.png")


def restore_thumbnail():
    if not THUMBNAIL.is_file() or THUMBNAIL.stat().st_size > 100:
        return
    try:
        with urlopen(ORIGINAL, timeout=60) as response:
            image = Image.open(io.BytesIO(response.read()))
        image.thumbnail((1400, 1400))
        image.save(THUMBNAIL, optimize=True)
    except OSError as error:
        print(f"Warning: could not restore {THUMBNAIL}: {error}", file=sys.stderr)


if __name__ == "__main__":
    if sys.argv[1:] == ["ping"]:
        ping()
    else:
        restore_thumbnail()
        build()
