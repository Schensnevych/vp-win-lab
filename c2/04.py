import urllib.request
SITE='https://'+LOGIN.lower()+'.github.io/pr1-bakery/'
def edge(url,title,n,box=(60,30,1000,700),wait=6):
    sh('taskkill /f /im msedge.exe');time.sleep(1)
    subprocess.Popen(['cmd','/c','start','','msedge','--no-first-run','--no-default-browser-check','--hide-crash-restore-bubble','--new-window',url]);time.sleep(wait)
    w=focus(title,box);time.sleep(1);x,y=w.left,w.top
    pg.click(x+746,y+102);time.sleep(.5);pg.click(x+850,y+560);pg.moveTo(1590,700);time.sleep(1);shot(n,title)
def site(needle,mx=300):
    t=time.time()
    while time.time()-t<mx:
        try:
            if needle in urllib.request.urlopen(urllib.request.Request(SITE+'?'+str(time.time()),headers={'Cache-Control':'no-cache'})).read().decode('utf8'):return True
        except Exception as e:print(e)
        time.sleep(6)
    return False
edge((P/'index.html').as_uri(),'Колосок','b_local');publish('b')
print(site('42 ₴'));edge(SITE,'Колосок','b_site1');publish('b2')
ed('index.html','42 ₴','45 ₴')
cmd('clear');cmd('git status --short');cmd('git diff');shot('t_diff','MINGW64')
cmd('clear');cmd('git add index.html');cmd('git commit -m "Оновити ціну житнього хліба"');cmd('git push',6);shot('t_push2','MINGW64')
ed('README.md','буде додано після публікації.',SITE)
cmd('clear');cmd('git commit -am "Додати посилання на сайт"');cmd('git push',6);cmd('git log --oneline');cmd('git status');shot('t_log5','MINGW64');publish('c')
print(site('45 ₴',150));edge(SITE,'Колосок','b_site2')
