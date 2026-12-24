import json
sd=Path(W+'\\code\\data\\user-data\\User');sd.mkdir(parents=True,exist_ok=True)
sd.joinpath('settings.json').write_text(json.dumps({'workbench.colorTheme':'Default Light Modern','workbench.startupEditor':'none','security.workspace.trust.enabled':False,'telemetry.telemetryLevel':'off','update.mode':'none','editor.fontSize':14,'chat.commandCenter.enabled':False,'workbench.secondarySideBar.defaultVisibility':'hidden','editor.minimap.enabled':False,'git.openRepositoryInParentFolders':'never','extensions.ignoreRecommendations':True,'chat.disableAIFeatures':True}))
def code(n,line=15,wait=9):
    sh('taskkill /f /im Code.exe')
    subprocess.Popen([W+'\\code\\Code.exe',str(P),'-g',str(P/'index.html')+':%d'%line],cwd=str(P));time.sleep(wait)
    focus('Visual Studio Code',(60,30,1200,760));pg.press('esc');time.sleep(1.5);pg.moveTo(1590,700);time.sleep(1);shot(n,'Visual Studio Code')
cmd('clear');cmd('git switch new-price');cmd('git merge main');cmd('git status');shot('t2_conflict','MINGW64')
code('v2_conflict');publish('e')
cmd('clear');cmd('git merge --abort');cmd('git status');cmd('git merge main');cmd('git diff --check');shot('t2_check','MINGW64')
s=(P/'index.html').read_text(encoding='utf8')
import re
s=re.sub(r'<<<<<<<.*?>>>>>>>[^\n]*\n','        <p class="card__note">На житній заквасці · 50 ₴</p>\n',s,flags=re.S)
(P/'index.html').write_text(s,encoding='utf8',newline='\n')
code('v2_fixed')
cmd('clear');cmd('git diff --check');cmd('git add index.html');cmd('git status');shot('t2_added','MINGW64')
cmd('clear');cmd('git commit --no-edit');cmd('git push',6);shot('t2_push3','MINGW64')
