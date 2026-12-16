"""Export an analytics-free, noindex review; production output remains normal."""
from pathlib import Path
import argparse,os,re,shutil,subprocess,sys

ROOT=Path(__file__).resolve().parents[1]

def build(destination):
    subprocess.run([sys.executable,'scripts/build_site.py','--regenerate'],cwd=ROOT,
      env={**os.environ,'SITE_BUILD_VERSION':'applications-keywords-review-4'},check=True)
    shutil.copytree(ROOT/'_site',destination,dirs_exist_ok=True)
    for page in destination.rglob('*.html'):
        html=page.read_text()
        html=html.replace('name="robots" content="index,follow"','name="robots" content="noindex,nofollow"')
        html=re.sub(r'<script async src="https://www.googletagmanager.com/gtag/js[^>]*></script>\s*<script>.*?</script>','',html,flags=re.S)
        html=html.replace('<noscript><base href="https://jadewavesenterprise.com/">','<noscript><base href="/">')
        assert 'googletagmanager.com' not in html
        page.write_text(html)
    (destination/'robots.txt').write_text('User-agent: *\nDisallow: /\n')
    print('Prepared local review at',destination)

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('destination',type=Path)
    build(parser.parse_args().destination.resolve())
