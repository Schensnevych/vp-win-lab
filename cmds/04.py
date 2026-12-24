focus('MINGW64')
cmd('clear');cmd('git remote add origin https://github.com/'+LOGIN+'/pr1-bakery.git');cmd('git push -u origin main',7);cmd('git status')
shot('t_push','MINGW64')
