s=open('lab/ps.py',encoding='utf8').read()
i=s.index("win_(['powershell.exe'");j=s.index("win_(['cmd.exe'")
exec(s[:i]+s[j:])
