from pathlib import Path
import re,shutil,sys
src=Path('site')
dst=Path(sys.argv[1])
tracker='<script defer data-domain="perfectmediaserver.com" src="https://plausible.ktz.cloud/js/plausible.js"></script>'
gate="""<script>if(location.hostname==="perfectmediaserver.com"){const s=document.createElement("script");s.dataset.domain="perfectmediaserver.com";s.src="https://plausible.ktz.cloud/js/plausible.js";document.head.appendChild(s)}</script>"""
assert not dst.exists()
for p in src.rglob('*'):
 assert not p.is_symlink()
 if not p.is_file():continue
 if p.suffix in ['.bak','.psd','.map']:continue
 assert p.suffix in '.png .jpg .gif .webp .svg .js .html .css .gz .xml .json .sh'.split() and not p.name.startswith('.') and p.stat().st_size<25*1024*1024,p
 q=dst/p.relative_to(src); q.parent.mkdir(parents=True,exist_ok=True)
 if p.suffix=='.html':
  html=p.read_text();assert html.count(tracker)==1,p
  q.write_text(html.replace(tracker,gate).replace('5;url=https://perfectmediaserver.com','5;url=/'))
 else:shutil.copyfile(p,q)
(dst/'_headers').write_text('/scripts/*\n  Content-Type: text/plain; charset=utf-8\n  X-Content-Type-Options: nosniff\n')
redirects=[]
for name in ('mergerfs','snapraid','docker','docker-compose','proxmox','zfs'):
 assert (dst/'02-tech-stack'/name/'index.html').is_file()
 for suffix in ['','/']:
  redirects.append(f'/tech-stack/{name}{suffix} /02-tech-stack/{name}/ 301')
(dst/'_redirects').write_text('\n'.join(redirects)+'\n')
print('Staged',sum(p.is_file() for p in dst.rglob('*')),'files including',len(list(dst.rglob('*.html'))),'HTML pages. Backup, PSD and source maps excluded. Analytics restricted to live apex.')
