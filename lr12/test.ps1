# Walks through LR 1-2 the way a student would (Windows PowerShell 5.1)
$ErrorActionPreference = 'Continue'
[Console]::OutputEncoding = [Text.Encoding]::UTF8
$OutputEncoding = [Text.Encoding]::UTF8
$log = "$env:RUNNER_TEMP\log.txt"
$utf8 = New-Object Text.UTF8Encoding($false)
function Note($t) { Add-Content $log -Value @("", "=== $t") -Encoding UTF8 }
function Run($c) {
  Add-Content $log -Value "PS> $c" -Encoding UTF8
  $global:LASTEXITCODE = 0
  $o = Invoke-Expression "$c 2>&1" | ForEach-Object { "$_" }
  if ($o) { Add-Content $log -Value $o -Encoding UTF8 }
  Add-Content $log -Value "[exit=$LASTEXITCODE]" -Encoding UTF8
}
function Put($path, $text) { [IO.File]::WriteAllText((Join-Path (Get-Location) $path), $text, $utf8) }

Note "environment"
Run '$PSVersionTable.PSVersion.ToString()'
Run 'git --version'
git config --global user.name "olena-dev"
git config --global user.email "1+olena-dev@users.noreply.github.com"
git config --global core.autocrlf true
git config --global init.defaultBranch master
$remote = "$env:RUNNER_TEMP\remote.git"
git init -q --bare $remote
git config --global url."$($remote.Replace('\','/'))".insteadOf "https://github.com/olena-dev/vp-app.git"

Note "materials in vp (sec 2.2)"
New-Item -ItemType Directory -Force "$HOME\vp" | Out-Null
Set-Location "$HOME\vp"
$m = "$HOME\vp\materials"
New-Item -ItemType Directory -Force "$m\css", "$m\v01\images" | Out-Null
Set-Location $m
Put "css\style.css" (":root {" + [Environment]::NewLine + "  --color-bg: #F5F7FA;" + [Environment]::NewLine + "}" + [Environment]::NewLine)
Put "gitignore.txt" ("*.log" + [Environment]::NewLine + ".env" + [Environment]::NewLine)
Put "README.md" "# Назва екрана"
foreach ($n in 'tales','detective','atlas') { Put "v01\images\$n.png" "png" }

Note "step 6-8"
Run 'mkdir $HOME\vp\vp-app -Force'
Copy-Item "$m\css", "$m\README.md", "$m\gitignore.txt", "$m\v01\images" "$HOME\vp\vp-app" -Recurse
Run 'cd $HOME\vp\vp-app'
Run 'Get-ChildItem -Force -Name'

Note "step 9"
Run 'git init'
Run 'mv gitignore.txt .gitignore'
Run 'git add .gitignore css images'
Run 'git commit -m "Додати стилі та зображення"'
Run 'git branch -M main'
Run 'git remote add origin https://github.com/olena-dev/vp-app.git'
Run 'git push -u origin main'
Run 'git status'

Note "steps 10-12 (Emmet skeleton + student code), then Format On Save = Prettier"
$head = '<!DOCTYPE html>|<html lang="uk">|<head>|  <meta charset="UTF-8">|  <meta name="viewport" content="width=device-width, initial-scale=1.0">|  <title>Бібліотека: головна</title>|  <meta name="description" content="Навчальна сторінка бібліотеки.">|  <link rel="stylesheet" href="css/style.css">|</head>|<body>'
$nav = '<a class="skip-link" href="#main">Перейти до вмісту</a>|<header class="site-header"><nav class="site-nav" aria-label="Головна"><ul>|<li><a href="index.html" aria-current="page">Головна</a></li>|<li><a href="details.html">Казки</a></li>|<li><a href="#extra">Як замовити</a></li>|</ul></nav></header>'
$body = '<main class="screen" id="main"><h1 class="title">Бібліотека</h1><ul class="list">|<li class="card" id="tales" data-price="45"><h2 class="card__name"><a href="details.html">Казки</a></h2><p class="card__note">Тиждень прокату · 45 ₴</p></li>|</ul>|<section id="extra" aria-labelledby="extra-title"><h2 id="extra-title">Як замовити</h2><ol><li>Оберіть.</li><li>Прийдіть.</li><li>Заберіть.</li></ol></section>|</main>|<footer class="site-footer"><p>Навчальний проєкт · 2026</p><p><a href="https://github.com/olena-dev/vp-app">Код сторінки на GitHub</a></p></footer>|</body>|</html>'
$page = ("$head|$nav|$body").Replace('|', [Environment]::NewLine)
Put "index.html" $page
$det = $page.Replace('<h2 class="card__name"><a href="details.html">Казки</a></h2>', '<h2 class="card__name">Казки</h2>').Replace('</ul>' + [Environment]::NewLine + '<section', '</ul><figure><img src="images/tales.png" alt="Чарівна паличка" width="800" height="600"><figcaption>Ілюстрація</figcaption></figure>' + [Environment]::NewLine + '<section')
Put "details.html" $det
Run 'npx.cmd --yes prettier@3 --write index.html details.html'
Run 'Get-Content index.html -TotalCount 9 -Encoding UTF8'

Note "step 15 and 22"
Run 'git add index.html'
Run 'git commit -m "Додати головну сторінку з картками"'
Run 'git push'
Run 'git add details.html images'
Run 'git commit -m "Додати сторінку Details"'
Run 'git push'

Note "step 23: clean student PC - no Java, Windows user name with a space"
$env:PATH = (($env:PATH -split ';') | Where-Object { $_ -and -not (Test-Path (Join-Path $_ 'java.exe')) }) -join ';'
$env:JAVA_HOME = ''
$env:npm_config_cache = "$env:RUNNER_TEMP\Olena Petrenko\npm-cache"
Run 'node --version'
Run 'npm.cmd --version'
Run 'where.exe java'
Note "23a: first run as written (--yes replaces the y answer)"
Run 'npx.cmd --yes vnu-jar@latest index.html details.html'
Note "23b: second run as written"
Run 'npx.cmd --yes vnu-jar@latest index.html details.html'
Note "23c: proposed fix"
Run 'npx.cmd --yes vnu-jar@latest --filterpattern ".*Trailing slash.*" index.html details.html'
Note "23d: fix still reports real errors"
Put "bad.html" ('<!DOCTYPE html><html lang="uk"><head><meta charset="UTF-8" /><title>x</title></head><body><main><h1>a</h1><h3>b</h3><ul><div></div></ul><img src="a.png" /><section><p>c</p></section></main></body></html>')
Run 'npx.cmd --yes vnu-jar@latest --filterpattern ".*Trailing slash.*" bad.html'
Note "table 11 fallback html-validate"
Run 'npx.cmd --yes html-validate@latest index.html details.html'
Run 'npx.cmd --yes html-validate@latest --preset recommended,prettier index.html details.html'
Run 'npx.cmd --yes html-validate@latest --preset "recommended,prettier" index.html details.html'
Note "npx under default execution policy"
Run 'powershell -NoProfile -ExecutionPolicy Restricted -Command "npx --version"'
Run 'powershell -NoProfile -ExecutionPolicy Restricted -Command "npx.cmd --version"'
Remove-Item bad.html

Note "step 24 fix in index.html, then steps 26-27 as written"
Add-Content index.html "<!-- fix -->" -Encoding UTF8
Add-Content README.md " done" -Encoding UTF8
Run 'git add README.md'
Run 'git commit -m "Оформити README"'
Run 'git push'
Run 'git log --oneline'
Run 'git status'
Note "proposed step 27"
Run 'git add README.md index.html details.html css'
Run 'git commit -m "Оформити README і виправити зауваження"'
Run 'git push'
Run 'git status'
Run 'git log --oneline'

Note "second class (sec 2.2)"
Set-Location $HOME
Rename-Item "$HOME\vp" "$HOME\vp-old"
Run 'mkdir $HOME\vp -Force'
Run 'cd $HOME\vp'
Run 'git clone https://github.com/olena-dev/vp-app.git'

Note "steps 13-14: sizes of all 10 variants in Chrome 390x844, Windows fonts"
New-Item -ItemType Directory -Force "$env:RUNNER_TEMP\m" | Out-Null
Set-Location "$env:RUNNER_TEMP\m"
$env:npm_config_cache = "$env:RUNNER_TEMP\npm2"
npm.cmd i playwright-core@latest 2>&1 | Out-Null
Copy-Item "$env:GITHUB_WORKSPACE\lr12\measure.js" .
Run 'node measure.js'
