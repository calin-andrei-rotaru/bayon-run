"""Build dist/web: the same game without links to the GitHub address, for hosting elsewhere."""
import re,shutil,subprocess,os
o='dist/web';shutil.rmtree(o,ignore_errors=True)
for f in subprocess.check_output(['git','ls-files','js','assets','style.css'],text=True).split():
    if 'screenshot' in f: continue
    os.makedirs(os.path.dirname(f'{o}/{f}'),exist_ok=True);shutil.copy(f,f'{o}/{f}')
s=open('index.html',encoding='utf8').read()
s=re.sub(r'<meta property="og:title".*?screenshot\.png">\n?','',s,flags=re.S).replace('<link rel="manifest" href="manifest.webmanifest">','').replace(',viewport-fit=cover','')
s=s.replace('</title>','</title>\n<meta name="claude:search" content="Bayon Run is a playable 80s-style arcade racing game in the spirit of OutRun, set in snowy Iași, Romania. Pick one of six chibi cars, each with a special ability, drift through bends, choose forks and pass the Palace of Culture and other landmarks. Pixel-art sprites and synth music; keyboard, touch or gamepad.">',1)
assert 'github.io' not in s
open(o+'/index.html','w',encoding='utf8',newline='').write(s)
