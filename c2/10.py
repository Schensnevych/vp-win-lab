cmd('clear');cmd('git switch main');cmd('git pull --prune',6);cmd('git branch -d issue-3-info');shot('t3_final','MINGW64')
cmd('clear');cmd('git tag -a v1.0.0 -m "Версія 1.0.0: блок «Години роботи»"');cmd('git push origin v1.0.0',6);cmd('git tag -n')
cmd('git log --oneline --graph --no-decorate -5');cmd('git log -1 --format="%h%d"');shot('t3_tag','MINGW64');publish('j')
print(site('зачинено',150));edge(SITE,'Колосок','b3_site')
