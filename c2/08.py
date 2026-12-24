def edge(url,title,n,box=(60,30,1000,700),wait=6):
    sh('taskkill /f /im msedge.exe');time.sleep(1)
    subprocess.Popen(['cmd','/c','start','','msedge','--no-first-run','--no-default-browser-check','--hide-crash-restore-bubble','--new-window',url]);time.sleep(wait)
    w=focus(title,box);time.sleep(1);x,y=w.left,w.top
    pg.click(x+746,y+102);time.sleep(.5);pg.click(x+850,y+560);pg.hotkey('ctrl','f5');time.sleep(4);pg.click(x+746,y+102);time.sleep(.5);pg.click(x+850,y+560);pg.moveTo(1590,700);time.sleep(1);shot(n,title)
cmd('clear');cmd('git switch main');cmd('git pull --prune',5);cmd('git branch -d new-price');cmd('git branch -a');shot('t2_final','MINGW64')
cmd('clear');cmd('git log --oneline --graph',2);shot('t2_graph','MINGW64');pg.press('q');publish('f')
cmd('clear');cmd('git switch -c issue-3-info')
ed('index.html','    </ul>\n  </main>','''    </ul>
    <section class="card info" id="info">
      <h2 class="card__name">Години роботи</h2>
      <ul class="info__list">
        <li>Понеділок – п’ятниця: 8:00–19:00</li>
        <li>Субота: 9:00–17:00</li>
        <li>Неділя: вихідний</li>
      </ul>
    </section>
  </main>''')
s=(P/'css/style.css').read_text(encoding='utf8')
(P/'css/style.css').write_text(s+'.info { margin-top: var(--gap-list); }\n.info__list { list-style: none; color: var(--color-muted); font-size: 14px; line-height: 17px; }\n',encoding='utf8',newline='\n')
code('v3_block',28)
cmd('git add index.html css/style.css');cmd('git commit -m "Додати блок «Години роботи»"');cmd('git push -u origin issue-3-info',6);shot('t3_push','MINGW64');publish('g')
cmd('clear');cmd('npx --yes html-validate@latest --rule heading-level:error index.html',25);shot('t3_validate','MINGW64');publish('h')
print(site('50 ₴',120));edge(SITE,'Колосок','b2_site')
