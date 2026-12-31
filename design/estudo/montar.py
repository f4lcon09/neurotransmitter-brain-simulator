"""Puts the visual study over a copy of the built site: python design/estudo/montar.py, then open /estudo/ on a server of output."""
import shutil
from pathlib import Path

HERE = Path(__file__).parent
OUT = HERE.parents[1] / "output"

shutil.copytree(OUT / "site", OUT / "estudo", dirs_exist_ok=True)
for name in ("estudo.css", "estudo.js"):
    shutil.copy(HERE / name, OUT / "estudo" / name)
page = (OUT / "estudo" / "index.html").read_text(encoding="utf-8")
first = '<script>let l="1";try{l=sessionStorage.getItem("look")||l}catch{}document.documentElement.dataset.look=l</script>'
page = page.replace('<link rel="stylesheet" href="style.css">', f'{first}<link rel="stylesheet" href="style.css"><link rel="stylesheet" href="estudo.css">')
page = page.replace('<script src="app.js"></script>', '<script src="app.js"></script><script src="estudo.js"></script>')
(OUT / "estudo" / "index.html").write_text(page, encoding="utf-8")
app = (OUT / "estudo" / "app.js").read_text(encoding="utf-8")
light = 'b.theme !== "light"'
assert app.count(light) == 1 and page.count("estudo.") == 2
(OUT / "estudo" / "app.js").write_text(app.replace(light, '(b.theme !== "light" && root.dataset.look !== "3")'), encoding="utf-8")
