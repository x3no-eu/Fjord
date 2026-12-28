"""Build the Kodi repository in a fresh directory, without Kodi user data."""
from pathlib import Path
import hashlib
import shutil
import xml.etree.ElementTree as ET
from zipfile import ZipFile, ZIP_DEFLATED
import subprocess
import sys
import re

subprocess.run([sys.executable, "scripts/build_webtv.py", "--check"], check=True)
out = Path(sys.argv[1])
out.mkdir(exist_ok=False)
index = ET.Element("addons")
links = {}
for name in ("skin.x3no.fjord", "repository.x3no.fjord"):
    src = Path(name)
    for xml in src.rglob("*.xml"):
        ET.parse(xml)
    meta = ET.parse(src / "addon.xml").getroot()
    version = meta.attrib["version"]
    if meta.attrib["id"] != name or not re.fullmatch(r"\d+\.\d+\.\d+", version):
        raise ValueError(name)
    index.append(meta)
    dest = out / name
    dest.mkdir()
    package = dest / f"{name}-{version}.zip"
    with ZipFile(package, "w", ZIP_DEFLATED) as z:
        for p in sorted(src.rglob("*")):
            if p.is_file() and not p.is_symlink() and p.suffix != ".pyc" and not any(x.startswith(".") or x in ("userdata", "__pycache__") for x in p.parts):
                if p.suffix == ".py":
                    compile(p.read_bytes(), str(p), "exec")
                z.write(p)
    with ZipFile(package) as z:
        if z.testzip() or f"{name}/addon.xml" not in z.namelist():
            raise ValueError(package)
    for asset in meta.findall(".//assets/*"):
        target = dest / asset.text
        target.parent.mkdir(exist_ok=True, parents=True)
        shutil.copyfile(src / asset.text, target)
    links[name.split(".")[0]] = package.relative_to(out).as_posix()
    print(package)
ET.ElementTree(index).write(out / "addons.xml", encoding="utf-8", xml_declaration=True)
(out / "addons.xml.md5").write_text(hashlib.md5((out / "addons.xml").read_bytes()).hexdigest())
(out / "index.html").write_text(Path("docs/index.html").read_text().replace("@repo@", links["repository"]).replace("@skin@", links["skin"]))
