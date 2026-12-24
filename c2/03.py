sh('git push https://github.com/'+REPO+'.git --delete win')
def edge(url,title,n,box=(60,30,1000,700),wait=6):
    sh('taskkill /f /im msedge.exe');time.sleep(1)
    subprocess.Popen(['cmd','/c','start','','msedge','--no-first-run','--no-default-browser-check','--disable-features=Translate,msEdgeSidebarV2','--hide-crash-restore-bubble','--new-window',url]);time.sleep(wait)
    w=focus(title,box);pg.press('esc');pg.moveTo(1590,700);time.sleep(1);shot(n,title)
edge((P/'index.html').as_uri(),'Колосок','b_local')
