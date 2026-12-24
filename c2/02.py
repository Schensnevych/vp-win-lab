pg.moveTo(1590,700)
cmd('clear');cmd('git remote add origin https://github.com/'+LOGIN+'/pr1-bakery.git');cmd('git push -u origin main',8);cmd('git status')
shot('t_push','MINGW64')
e=focus('File Explorer');pg.press('f5');time.sleep(1);shot('e_repo','File Explorer')
