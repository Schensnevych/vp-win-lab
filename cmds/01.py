import winreg
from pathlib import Path
LOGIN=REPO.split('/')[0];MAIL=os.environ['OWNER_ID']+'+'+LOGIN+'@users.noreply.github.com'
sh('powershell -c "Set-DisplayResolution -Width 1600 -Height 900 -Force"')
print(pg.size())
k=winreg.CreateKey(winreg.HKEY_CURRENT_USER,r'Software\Microsoft\Windows\CurrentVersion\Explorer\Advanced')
winreg.SetValueEx(k,'HideFileExt',0,winreg.REG_DWORD,0);winreg.SetValueEx(k,'Hidden',0,winreg.REG_DWORD,1)
P=Path(HOME)/'vp'/'pr1-bakery'
def wr(p,s):
    p=P/p;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(s,encoding='utf8',newline='\n')
def ed(p,*ab):
    s=(P/p).read_text(encoding='utf8')
    for a,b in zip(ab[::2],ab[1::2]):
        assert a in s,a
        s=s.replace(a,b,1)
    (P/p).write_text(s,encoding='utf8',newline='\n')
def edge(url,title,n,box=(60,30,1100,760),wait=6):
    subprocess.Popen(['cmd','/c','start','','msedge','--no-first-run','--no-default-browser-check','--disable-features=msEdgeSidebarV2','--new-window',url]);time.sleep(wait)
    w=focus(title,box);shot(n,title)
term(92,30,13)
cmd('git --version')
cmd('git config --global user.name "'+LOGIN+'"')
cmd('git config --global user.email "'+MAIL+'"')
cmd('git config --global init.defaultBranch main')
cmd('git config --global --list')
shot('t_config','MINGW64')
shot('desk')
cmd('clear');cmd('mkdir -p ~/vp/pr1-bakery');cmd('cd ~/vp/pr1-bakery');cmd('explorer .',4)
wr('README.md','# Назва закладу\n\nНавчальна сторінка: практична робота 1 з Web-програмування.\n\nСайт: буде додано після публікації.\n')
wr('gitignore.txt','# журнали програм\n*.log\n\n# секрети та локальні налаштування\n.env\n')
card=lambda a,b:'      <li class="card">\n        <h2 class="card__name">'+a+'</h2>\n        <p class="card__note">'+b+'</p>\n      </li>\n'
wr('index.html','<!DOCTYPE html>\n<html lang="uk">\n<head>\n  <meta charset="UTF-8">\n  <meta name="viewport" content="width=device-width, initial-scale=1">\n  <title>Назва закладу</title>\n  <link rel="stylesheet" href="css/style.css">\n</head>\n<body>\n  <main class="screen">\n    <h1 class="title">Назва закладу</h1>\n    <ul class="list">\n'+''.join(card('Позиція %d'%i,'Опис і ціна') for i in (1,2,3))+'    </ul>\n  </main>\n</body>\n</html>\n')
wr('css/style.css',''':root {
  --color-bg: #F5F7FA;
  --color-surface: #FFFFFF;
  --color-accent: #2F80ED;
  --color-text: #000000;
  --color-muted: #6B7280;
  --radius-card: 16px;
  --space-card: 16px;      /* p: відступ картки */
  --gap-card: 4px;         /* g: проміжок у картці */
  --gap-list: 12px;        /* G: проміжок у списку */
  --size-title: 28px;
  --font-main: Inter, "Segoe UI", Arial, sans-serif;
}
* { box-sizing: border-box; margin: 0; padding: 0; }
body { background: var(--color-bg); color: var(--color-text); font-family: var(--font-main); font-size: 16px; }
.screen { max-width: 390px; min-height: 100vh; margin: 0 auto; padding: 60px 16px 40px; }
.title { color: var(--color-accent); font-size: var(--size-title); line-height: 34px; margin-bottom: 26px; }
.list { display: flex; flex-direction: column; gap: var(--gap-list); list-style: none; }
.card { display: flex; flex-direction: column; gap: var(--gap-card); padding: var(--space-card); background: var(--color-surface); border-radius: var(--radius-card); }
.card__name { font-size: 16px; font-weight: 600; line-height: 19px; }
.card__note { color: var(--color-muted); font-size: 14px; line-height: 17px; }
''')
time.sleep(2);focus('File Explorer',(80,60,1000,560));time.sleep(1);shot('e_files','File Explorer')
