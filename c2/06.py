cmd('clear');cmd('git switch main');cmd('git pull --prune',5);cmd('git branch -d new-item');cmd('git log --oneline --graph -4');shot('t2_pull','MINGW64')
cmd('clear');cmd('git switch -c new-price')
ed('index.html','На заквасці · 45 ₴','На заквасці · 50 ₴')
cmd('git commit -am "Оновити значення в першій позиції"');cmd('git push -u origin new-price',6);shot('t2_price','MINGW64')
cmd('clear');cmd('git switch main')
ed('index.html','На заквасці · 45 ₴','На житній заквасці · 45 ₴')
cmd('git commit -am "Уточнити текст першої позиції"');cmd('git push',6);shot('t2_main','MINGW64');publish('d')
print(site('Круасан',150));edge(SITE,'Колосок','b2_site4')
import zipfile
p=W+'\\code.zip'
urllib.request.urlretrieve('https://update.code.visualstudio.com/latest/win32-x64-archive/stable',p)
zipfile.ZipFile(p).extractall(W+'\\code');os.makedirs(W+'\\code\\data',exist_ok=True);print(os.path.exists(W+'\\code\\Code.exe'))
