"""Build a private review; never deploys and never sends real enquiries."""
from pathlib import Path
import re,shutil,subprocess,sys
ROOT=Path(__file__).resolve().parents[1]
def build(destination):
 subprocess.run([sys.executable,'scripts/build_site.py','--regenerate'],cwd=ROOT,check=True)
 shutil.copytree(ROOT/'_site',destination,dirs_exist_ok=True)
 for file in destination.rglob('*.html'):
  s=file.read_text().replace('name="robots" content="index,follow"','name="robots" content="noindex,nofollow"')
  s=re.sub(r'<script async src="https://www.googletagmanager.com/gtag/js[^>]*></script>\s*<script>.*?</script>','',s,flags=re.S)
  s=re.sub(r'<script src="https://www.google.com/recaptcha/api.js[^>]*></script>','',s)
  s=s.replace('data-recaptcha-configured="true"','data-recaptcha-configured="false"')
  # Root-relative references prevent speculative requests before the project-base shim runs.
  s=re.sub(r'(?<![\w-])(href|src|poster)="(assets/|styles.css|script.js)',r'\1="/\2',s)
  file.write_text(s)
 (destination/'robots.txt').write_text('User-agent: *\nDisallow: /\n')
 print('Private positioning preview:',destination)
if __name__=='__main__':build(Path(sys.argv[1]).resolve())
