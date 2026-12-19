from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import time, csv, shutil, subprocess, datetime, zipfile
root=Path('data')
stamp=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).strftime('%Y%m%d-%H%M%S')
log=Path('test-evidence')/(stamp+'.txt')
def say(*args):
    print(*args,flush=True)
    with log.open('a') as f: print(*args,file=f)
say('Manila',stamp)
for command in ['docker exec invoice-worker tesseract --version','docker compose exec -T model ollama list','docker exec n8n n8n --version']:
    say(subprocess.check_output(command.split(),text=True).strip())
if any((root/'inbox').iterdir()): raise SystemExit('Clear inbox before testing')
tmp=Path('.tmp')
tmp.mkdir(exist_ok=True)
font=ImageFont.truetype('arial.ttf',52)
prefix='TEST'+stamp[-6:]
for i,kind in enumerate(['INVOICE','RECEIPT','INVOICE']):
    image=Image.new('RGB',(1400,1200),'white')
    draw=ImageDraw.Draw(image)
    for j,line in enumerate([kind,'Vendor: Cedar Market','Reference: '+prefix+str(i),'Date: 2026-10-15','Currency: PHP','Subtotal: 100.00','Tax: 12.00','Total: '+('129.00' if i==2 else '112.00')]):
        draw.text((90,80+j*125),line,font=font,fill='black')
    image.save(tmp/(prefix+str(i)+('.pdf' if i==1 else '.png')),resolution=150)
shutil.copyfile(tmp/(prefix+'0.png'),tmp/(prefix+'3.png'))
(tmp/(prefix+'4.png')).write_bytes(b'invalid')
start=time.monotonic()
for p in sorted(tmp.glob(prefix+'*')):
    p.replace(root/'inbox'/p.name)
rows={}
while time.monotonic()-start<600 and len(rows)<5:
    time.sleep(2)
    for state in ['Accepted','Exceptions']:
        path=root/(state+'.csv')
        if path.exists():
            with path.open(encoding='utf8') as f:
                for r in csv.DictReader(f):
                    name=r['file']
                    if name.startswith(prefix) and name not in rows:
                        say(round(time.monotonic()-start,1),state,r)
                        rows[name]=(state,r)
assert len(rows)==5
for i,(name,(s,r)) in enumerate(sorted(rows.items())):
    assert r['execution'].isdigit()
    if i<2:
        assert s=='Accepted' and r['vendor']=='Cedar Market' and r['reference']==prefix+str(i) and r['total']=='112.00' and r['kind'].lower()==['invoice','receipt'][i] and r['currency']=='PHP' and r['date']=='2026-10-15'
    else:
        assert s=='Exceptions' and r['reason']==['totals disagree','duplicate','UnidentifiedImageError'][i-2]
with zipfile.ZipFile(root/'Invoices.xlsx') as z:
    assert z.testzip() is None
    for i in range(5):
        assert (prefix+str(i)+'.').encode() in z.read('xl/worksheets/sheet%d.xml'%(1 if i<2 else 2))
say('PASS 5 routes, 2 accepted, 3 exceptions, CSV and workbook; elapsed seconds',round(time.monotonic()-start,1))
