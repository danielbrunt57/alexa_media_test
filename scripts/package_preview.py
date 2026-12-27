"""Package the exact integration snapshot for Marketplace/HACS."""
from pathlib import Path
import hashlib
import json
import zipfile

root = Path(__file__).resolve().parents[1]
component = root / "custom_components" / "alexa_media"
source = json.loads((root / "SOURCE.json").read_text())
manifest = json.loads((component / "manifest.json").read_text())
hacs = json.loads((root / "hacs.json").read_text())
assert manifest["domain"] == "alexa_media"
assert manifest["version"] == source["amp_version"]
assert hacs["zip_release"] and hacs["filename"] == "alexa_media.zip"
assert any(
    r.startswith("alexapy@https://")
    and source["alexapy_version"] in r
    and r.endswith("#sha256=" + source["alexapy_wheel_sha256"])
    for r in manifest["requirements"]
)
dist = root / "dist"
dist.mkdir(exist_ok=True)
archive = dist / "alexa_media.zip"
files = sorted(p for p in component.rglob("*") if p.is_file() and "__pycache__" not in p.parts and p.suffix != ".pyc")
with zipfile.ZipFile(archive, "w", compression=zipfile.ZIP_DEFLATED) as z:
    for file in files:
        info = zipfile.ZipInfo(file.relative_to(component).as_posix(), (1980, 1, 1, 0, 0, 0))
        info.compress_type = zipfile.ZIP_DEFLATED
        info.external_attr = 0o644 << 16
        z.writestr(info, file.read_bytes())
with zipfile.ZipFile(archive) as z:
    assert z.testzip() is None
    assert set(z.namelist()) == {p.relative_to(component).as_posix() for p in files}
    assert json.loads(z.read("manifest.json")) == manifest
digest = hashlib.sha256(archive.read_bytes()).hexdigest()
(dist / "SHA256SUMS").write_text(f"{digest}  alexa_media.zip\n")
print(f"{manifest['version']}: {len(files)} files, SHA256 {digest}")
