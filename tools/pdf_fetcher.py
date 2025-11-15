import requests
from pathlib import Path
def download_pdf(url, out_dir='data/pdfs'):
    Path(out_dir).mkdir(parents=True, exist_ok=True)
    filename = out_dir + '/' + url.split('/')[-1]
    r = requests.get(url, timeout=20)
    r.raise_for_status()
    with open(filename, 'wb') as f:
        f.write(r.content)
    return filename
