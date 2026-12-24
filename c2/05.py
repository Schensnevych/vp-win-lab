cmd('clear');cmd('git switch main');cmd('git pull',5);cmd('git switch -c new-item');cmd('git branch');shot('t2_switch','MINGW64')
ed('index.html','    </ul>',card('Круасан','З маслом · 48 ₴')+'    </ul>')
cmd('clear');cmd('git diff');cmd('git add index.html');cmd('git commit -m "Додати четверту позицію"');shot('t2_commit','MINGW64')
cmd('clear');cmd('git push -u origin new-item',6);cmd('git branch');shot('t2_push','MINGW64')
