"""Run only after verifying the public GitHub Release asset exists."""
from pathlib import Path
from urllib.request import Request, urlopen
root=Path(__file__).resolve().parent
url="https://github.com/firewalker02/firewalker02.github.io/releases/download/research-data-v1/Datathon_Dashboard_Final_V.twbx"
with urlopen(Request(url,method="HEAD"),timeout=30) as r:
    if r.status!=200: raise RuntimeError("Release asset not accessible")
old='<p class="notice">The complete packaged workbook includes three large CSV datasets. It is being staged separately for a GitHub Release because it exceeds the ordinary Git file-size limit. The download will be enabled after the release asset is uploaded.</p>'
new=f'<a class="btn primary" href="{url}">Download complete Tableau workbook and embedded datasets (360 MiB)</a>'
for p in [root/"research-data/index.html",root/"uoft/visualizations/d3.html"]:
    s=p.read_text(encoding="utf-8");p.write_text(s.replace(old,new),encoding="utf-8")
print("Large workbook download enabled. Commit these changes to GitHub.")
