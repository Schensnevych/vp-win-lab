import os,sys,time,subprocess,base64,glob,traceback,ctypes,ctypes.wintypes
ctypes.windll.user32.SetProcessDPIAware()
import pyautogui as pg,pyperclip,pygetwindow as gw
from PIL import ImageGrab
pg.FAILSAFE=False
W=os.getcwd();LAB=W+'\\lab';OUT=W+'\\out';os.makedirs(OUT,exist_ok=True)
GB=r'C:\Program Files\Git';REPO=os.environ['REPO'];HOME=os.path.expanduser('~')
def sh(c,**k):
    r=subprocess.run(c,shell=True,capture_output=True,text=True,encoding='utf8',errors='replace',**k);print('>',c,r.stdout[-1500:],r.stderr[-1500:],flush=True);return r.stdout
def win(t):
    for _ in range(40):
        w=[x for x in gw.getAllWindows() if t.lower() in x.title.lower() and x.width>200]
        if w:return w[0]
        time.sleep(.5)
    raise Exception('no window '+t+str(gw.getAllTitles()))
def focus(t,box=None):
    w=win(t)
    try:
        if box:
            w.restore();w.moveTo(box[0],box[1]);w.resizeTo(box[2],box[3])
        pg.press('alt');w.activate()
    except Exception as e:print(e)
    time.sleep(.7);return w
def shot(n,t=None):
    time.sleep(.5)
    if t:
        w=focus(t);time.sleep(.4)
        r=ctypes.wintypes.RECT();ctypes.windll.dwmapi.DwmGetWindowAttribute(w._hWnd,9,ctypes.byref(r),16)
        im=ImageGrab.grab((r.left,r.top,r.right,r.bottom))
    else:im=ImageGrab.grab()
    im.save(OUT+'\\'+n+'.png');print('shot',n,im.size,flush=True)
def term(cols=92,rows=30,fs=13):
    subprocess.Popen([GB+r'\usr\bin\mintty.exe','-o','FontHeight=%d'%fs,'-s','%d,%d'%(cols,rows),'-p','20,20','-i','/mingw64/share/git/git-for-windows.ico','/usr/bin/bash','--login','-i'],cwd=HOME)
    time.sleep(4)
def cmd(c,wait=1.5):
    focus('MINGW64');pyperclip.copy(c);pg.hotkey('shift','insert');time.sleep(.4);pg.press('enter');time.sleep(wait)
def key(*k):
    pg.hotkey(*k);time.sleep(.5)
def publish(n):
    e=dict(os.environ,GIT_DIR=W+'\\s.git',GIT_WORK_TREE=OUT)
    if not os.path.exists(W+'\\s.git'):sh('git init',env=e)
    sh('git add -A',env=e);sh('git -c user.name=x -c user.email=x@example.com commit -m s',env=e)
    sh('git push -f https://github.com/'+REPO+'.git HEAD:refs/shots/s',env=e)
subprocess.run(['git','config','--system','http.https://github.com/.extraheader','AUTHORIZATION: basic '+base64.b64encode(('x-access-token:'+os.environ['TOKEN']).encode()).decode()])
done=set();t0=time.time()
while time.time()-t0<5*3600:
    subprocess.run('git -C lab pull -q',shell=True)
    for f in sorted(glob.glob(LAB+'\\cmds\\*.py')):
        if f in done:continue
        done.add(f);n=os.path.basename(f)[:-3];log=''
        try:
            src=open(f,encoding='utf8').read()
            if src.strip()=='STOP':sys.exit()
            exec(src,globals());log='ok'
        except Exception:log=traceback.format_exc();shot('err-'+n)
        print(n,log,flush=True);open(OUT+'\\'+n+'.log','w',encoding='utf8').write(log);publish(n)
    time.sleep(6)
