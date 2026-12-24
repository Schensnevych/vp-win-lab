s1=open(LAB+'\\cmds\\01.py',encoding='utf8').read();i=s1.index('term(92');s2=open(LAB+'\\cmds\\02.py',encoding='utf8').read()
exec(s1[:i],globals())
win0=win
def win(t):return win0('64:' if t=='MINGW64' else t)
def term(cols=92,rows=30,fs=13):
    Path(HOME,'.minttyrc').write_text('FontHeight=%d\nColumns=%d\nRows=%d\nFont=Consolas\n'%(fs,cols,rows))
    subprocess.Popen([GB+r'\usr\bin\mintty.exe','-p','20,20','/usr/bin/bash','--login','-i'],cwd=HOME);time.sleep(5)
for w in gw.getAllWindows():
    if 'hosted-compute-agent' in w.title:w.minimize()
term();shot('t0');publish('t0');sh('taskkill /f /im mintty.exe')
exec(s1[i:],globals());publish('a')
exec(s2[s2.index("cmd('clear');cmd('git init')"):],globals())
