import os
exec(open('lab/run.py',encoding='utf8').read().split('done=set()')[0])
import shutil,urllib.request
from pathlib import Path
H=Path(HOME)
sh('git config --global user.name olena-dev');sh('git config --global user.email 12345+olena-dev@users.noreply.github.com');sh('git config --global init.defaultBranch main')
sh('git clone -q https://github.com/Schensnevych/pr1-bakery.git src')
def files(d):
    for a,b in (('index.html','index.html'),('README.md','README.md'),('.gitignore','gitignore.txt')):shutil.copy('src/'+a,d/b)
    (d/'css').mkdir(exist_ok=True);shutil.copy('src/css/style.css',d/'css/style.css')
def go(t,c,wait=1.6):
    focus(t);pyperclip.copy(c);pg.hotkey('ctrl','v');time.sleep(.6);pg.press('enter');time.sleep(wait)
def win_(args,t):
    subprocess.Popen(['conhost.exe']+args,cwd=HOME);time.sleep(5);focus(t,(60,30,900,640));time.sleep(1)
def run(t,p,first,mv,rm,npx,clr):
    try:
        D=H/'vp'/'pr1-bakery'
        go(t,'git --version')
        for c in first:go(t,c)
        shot(p+'0',t);files(D)
        go(t,clr);go(t,'git init');go(t,mv);go(t,'git status');shot(p+'1',t)
        go(t,clr);go(t,'git add .gitignore README.md');go(t,'git commit -m "Додати .gitignore і README"');go(t,'echo test > test.log');go(t,'git check-ignore -v test.log');go(t,rm);go(t,'git log --oneline');go(t,'git log -1 --format="%h%d"');shot(p+'2',t)
        go(t,'git add .');go(t,'git commit -m "Додати сторінку"');s=(D/'index.html').read_text(encoding='utf8').replace('50 ₴','55 ₴');(D/'index.html').write_text(s,encoding='utf8',newline='\n')
        go(t,clr);go(t,'git diff');pg.press('q');go(t,'git log --oneline --graph --no-decorate -5');pg.press('q');time.sleep(1);shot(p+'3',t)
        go(t,clr)
        for c in npx:go(t,c,20)
        shot(p+'4',t)
        go(t,clr);go(t,'explorer .',4);shot(p+'5')
    except Exception:
        open(OUT+'\\'+p+'.log','w').write(traceback.format_exc());shot(p+'err')
    publish(p)
win_(['powershell.exe','-NoLogo','-NoProfile','-ExecutionPolicy','Restricted','-NoExit','-Command',"$host.UI.RawUI.WindowTitle='Windows PowerShell'"],'Windows PowerShell')
run('Windows PowerShell','p',['mkdir -p ~/vp/test-p','mkdir ~/vp/pr1-bakery','cd ~/vp/pr1-bakery'],'mv gitignore.txt .gitignore','rm test.log',['npx --yes html-validate@latest --rule heading-level:error index.html','npx.cmd --yes html-validate@latest --rule heading-level:error index.html'],'clear')
go('Windows PowerShell','exit')
shutil.move(str(H/'vp'),str(H/'vp_ps'))
win_(['cmd.exe','/k','title Command Prompt'],'Command Prompt')
run('Command Prompt','c',['mkdir "%USERPROFILE%\\vp\\pr1-bakery"','cd /d "%USERPROFILE%\\vp\\pr1-bakery"'],'ren gitignore.txt .gitignore','del test.log',['npx --yes html-validate@latest --rule heading-level:error index.html'],'cls')
