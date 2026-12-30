"""EIDF static site generator."""
import os

# The public address. The former GitHub Pages address is mapped to it, so an outdated workflow cannot bring it back.
DOMAIN = "https://eidf.dpdns.org/"
if os.environ.get("SITE_URL", "").rstrip("/") in ("", "https://egyptdigitalrights.github.io"):
    os.environ["SITE_URL"] = DOMAIN
