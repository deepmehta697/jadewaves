"""Build the review site and an isolated, local-only mock enquiry harness."""
from pathlib import Path
import sys,re
from build_private_preview import build
preview=Path(sys.argv[1]).resolve();build(preview)
# Audit-only mode decodes every image before a full-page screenshot. Normal
# review pages retain native lazy loading and production assets are untouched.
audit_script="""<script>if(new URLSearchParams(location.search).get('visual-audit')==='1'){document.documentElement.dataset.visualAudit='true';document.addEventListener('DOMContentLoaded',async()=>{const imgs=[...document.images];imgs.forEach(img=>img.loading='eager');await Promise.all(imgs.map(img=>img.decode().catch(()=>{})));document.documentElement.dataset.auditImagesReady='true';});}</script><style>html[data-visual-audit] *{animation:none!important;transition:none!important;scroll-behavior:auto!important}</style>"""
for page in preview.rglob('*.html'):
 page.write_text(page.read_text().replace('</head>',audit_script+'</head>'))
s=(preview/'products/steel-shots/index.html').read_text()
s=s.replace('data-recaptcha-configured="false"','data-recaptcha-configured="true"')
s=s.replace('name="company_website"','name="g-recaptcha-response" value="local-preview-token"><input type="hidden" name="company_website"',1)
# Mock before deferred site scripts. The harness can never contact the CRM.
mock='''<script>window.fetch=async function(url,options){var result=document.getElementById('mock-payload');if(result)result.textContent=options.body;return {ok:true,json:async()=>({success:true,message:'Mock submission confirmed. No enquiry was sent.'})};};window.grecaptcha={reset:function(){}};</script>'''
s=s.replace('</head>',mock+'</head>')
s=s.replace('<main ', '<aside style="padding:1rem;background:#ffe4a2">LOCAL QA ONLY — all submissions are mocked; no email is sent.</aside><pre id="mock-payload" style="white-space:pre-wrap;overflow-wrap:anywhere"></pre><main ',1)
(preview/'qa').mkdir(exist_ok=True);(preview/'qa/enquiry.html').write_text(s)
print('Local-only mock form: /qa/enquiry.html')
