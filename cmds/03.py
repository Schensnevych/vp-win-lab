sh('taskkill /f /im mintty.exe');sh('taskkill /f /im WindowsTerminal.exe')
win0=win
def win(t):return win0('64:' if t=='MINGW64' else t)
def term(cols=92,rows=30,fs=13):
    Path(HOME,'.minttyrc').write_text('FontHeight=%d\nColumns=%d\nRows=%d\nFont=Consolas\n'%(fs,cols,rows))
    subprocess.Popen([GB+r'\usr\bin\mintty.exe','-p','20,20','-i','/git-bash.exe','/usr/bin/bash','--login','-i'],cwd=HOME);time.sleep(5)
s=open(LAB+'\\cmds\\02.py',encoding='utf8').read()
exec(s[s.index('s=open('):],globals())
