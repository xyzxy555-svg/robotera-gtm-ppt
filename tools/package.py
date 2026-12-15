"""Package the editable Skill in this repository for local import. Python 3.10+."""
from hashlib import sha256
from io import BytesIO
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo
import gzip
import argparse
import json

ROOT = Path(__file__).resolve().parents[1]
ORDER = ("assets/black-theme.pptx", "assets/logistics-01-09.pdf",
         "assets/logistics-10-16.pdf", "assets/logistics-17-22.pdf",
         "assets/logistics-23-27.pdf", "assets/logistics-28-34.pdf",
         "assets/icon.png", "scripts/requirements.txt", "references/quickstart.md")


def entries():
    yield "SKILL.md"
    for directory in ("assets", "references", "scripts"):
        for f in sorted((ROOT / directory).iterdir()):
            if not f.is_file() or f.name.startswith("."):
                continue
            key = f.relative_to(ROOT).as_posix()
            if key not in ORDER and f.suffix.lower() in {".png", ".jpg", ".txt", ".py", ".md", ".json", ".pptx", ".pdf", ".ps1"}:
                yield key
    for ref in sorted((ROOT / "assets" / "native").glob("*.xml")):
        yield ref.relative_to(ROOT).as_posix()
    yield from ORDER


def build():
    buf = BytesIO()
    total = 0
    paths = list(entries())
    if len(paths) > 1024:
        raise ValueError("Too many files")
    with ZipFile(buf, "w") as z:
        for path in paths:
            p = ROOT / path
            if p.is_symlink() or not p.resolve().is_relative_to(ROOT):
                raise ValueError(f"Unsafe path: {path}")
            data = p.read_bytes()
            if path.endswith(".json"):
                json.loads(data.decode("utf-8"))
            if path.endswith(".xml"):
                data = gzip.compress(data, compresslevel=9, mtime=0)
                path += ".gz"
            total += len(data)
            if len(data) > 2_000_000:
                raise ValueError(f"File larger than 2 MB: {path}")
            meta = ZipInfo(path)
            meta.create_system = 3
            meta.external_attr = 0o100644 << 16
            z.writestr(meta, data, compress_type=ZIP_DEFLATED, compresslevel=9)
    if max(total, len(buf.getvalue())) > 16_000_000:
        raise ValueError("Archive or unpacked files exceed 16 MB")
    with ZipFile(buf) as archive:
        if archive.testzip() is not None:
            raise ValueError("CRC check failed")
    return buf.getvalue()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Compare all packaged files with source")
    opts = parser.parse_args()
    dest = ROOT / "dist" / "robotera-gtm-ppt.zip"
    payload = build()
    if opts.check:
        with ZipFile(dest) as existing, ZipFile(BytesIO(payload)) as new:
            if sorted(existing.namelist()) != sorted(new.namelist()):
                raise SystemExit("Archive contains the wrong files")
            for key in new.namelist():
                if existing.read(key) != new.read(key):
                    raise SystemExit(f"Archive content differs: {key}")
        payload = dest.read_bytes()
        expected = (dest.parent / "SHA256SUMS").read_text(encoding="ascii").split()[0]
        if sha256(payload).hexdigest() != expected:
            raise SystemExit("SHA256SUMS does not match")
    else:
        dest.parent.mkdir(exist_ok=True)
        dest.write_bytes(payload)
        (dest.parent / "SHA256SUMS").write_text(
            f"{sha256(payload).hexdigest()}  {dest.name}\n", encoding="ascii"
        )
    print(f"{dest.name}  {len(payload):,} bytes  SHA-256 {sha256(payload).hexdigest()}")
