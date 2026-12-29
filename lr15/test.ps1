$ErrorActionPreference = 'Continue'
[Console]::OutputEncoding = [Text.Encoding]::UTF8
$env:npm_config_yes = 'true'
function Say($t) { "`n=== $t" }
function Run($t, [scriptblock]$b) { "`n> $t"; & $b 2>&1 | ForEach-Object { "$_" }; "[ok=$? exit=$LASTEXITCODE]" }
function Put($p, $text) { [IO.File]::WriteAllText((Join-Path (Get-Location) $p), $text, (New-Object Text.UTF8Encoding $false)) }
"PS $($PSVersionTable.PSVersion)"; git --version; node --version; npm.cmd --version
git config --global user.name test; git config --global user.email test@example.com
git config --global init.defaultBranch main; git config --global core.autocrlf true

foreach ($fix in $false, $true) {
  Say "LAB 14-15, fix=$fix"
  $root = "$env:RUNNER_TEMP\vp$([int]$fix)"; mkdir $root -Force | Out-Null; Set-Location $root
  git init -q --bare remote.git
  git clone -q remote.git vp-app 2>&1 | Out-Null; Set-Location vp-app
  foreach ($f in 'index','details','order','done','info') { Put "$f.html" "<!doctype html>`n" }
  mkdir js -Force | Out-Null; Put 'js\data.js' "export const items = [];`n"
  Put '.gitignore' "Thumbs.db"
  git add -A 2>$null; git commit -qm base; git push -q -u origin main 2>&1 | Out-Null
  Run 'git switch main' { git switch main }
  Run 'git pull' { git pull }
  Run 'git switch -c tool' { git switch -c tool }
  Run 'npm.cmd init -y' { npm.cmd init -y }
  Run 'npm.cmd pkg set' { npm.cmd pkg set type=module "scripts.test=vitest run" }
  Run 'npm.cmd install -D vitest' { npm.cmd install -D vitest }
  Run 'Add-Content' { Add-Content .gitignore "`nnode_modules/" }
  Run 'mkdir tests -Force' { mkdir tests -Force | Out-Null }
  Get-Content .gitignore; Get-Content package.json
  Put 'tests\menu.fixture.js' "export const menu = [{ price: 45 }, { price: 55 }];`n"
  Put 'AGENTS.md' "# rules`n"; Put 'TASK.md' "# task <variant>`n"
  Run 'npm.cmd test (no tests)' { npm.cmd test }
  Run 'git status' { git status --short }
  Put 'TASK.md' "# task v1`n"
  Put 'tests\calc.test.js' "import { expect, test } from `"vitest`";`nimport { menu } from `"./menu.fixture.js`";`nimport { f } from `"../js/calc.js`";`ntest(`"sum`", () => expect(f(menu)).toBe(100));`n"
  Run 'npm.cmd test (no calc.js)' { npm.cmd test }
  Run 'step 8 git add' { git add .gitignore package.json package-lock.json AGENTS.md TASK.md tests }
  Run 'step 8 commit' { git commit -m "task and tests" }
  Add-Content TASK.md "clarified (step 10)"
  Put 'js\calc.js' "export const f = (m) => m.reduce((s, x) => s + x.price, 0);`n"
  Run 'npm.cmd test (pass)' { npm.cmd test }
  Run 'git diff HEAD -- tests package.json' { git diff HEAD -- tests package.json }
  if ($fix) { Run 'step 13 FIXED git add js/calc.js TASK.md' { git add js/calc.js TASK.md } }
  else { Run 'step 13 git add js/calc.js' { git add js/calc.js } }
  Run 'step 13 commit' { git commit -m "function" }
  Put 'js\calc.js' "export const f = () => 0;`n"
  Run 'npm.cmd test (broken)' { npm.cmd test }
  Run 'git restore js/calc.js' { git restore js/calc.js }
  Add-Content tests\calc.test.js 'test("edge", () => expect(f([])).toBe(0));'
  Run 'step 16 git add tests' { git add tests }
  Run 'step 16 commit' { git commit -m "edge" }
  Run 'step 16 git status (doc: clean)' { git status }
  Put 'tool.html' "<!doctype html>`n"; Put 'js\tool.js' "// ui`n"
  Run 'step 21 git add' { git add tool.html js index.html details.html order.html done.html info.html }
  Run 'step 21 commit' { git commit -m "page" }
  Run 'git grep innerHTML' { git grep -n innerHTML -- js }
  Run 'step 23 mkdir' { mkdir .github\workflows -Force | Out-Null }
  Put '.github\workflows\test.yml' "name: t`non: [push]`n"
  Run 'step 23 git add .github' { git add .github }
  Run 'step 23 commit' { git commit -m "ci" }
  Run 'step 23 git push -u origin tool' { git push -u origin tool }
  git clone -q ..\remote.git ..\merger 2>&1 | Out-Null; git -C ..\merger merge -q --no-ff -m merge origin/tool 2>&1 | Out-Null; git -C ..\merger push -q 2>&1 | Out-Null
  Run 'step 25 git switch main' { git switch main }
  Run 'step 25 git pull' { git pull }
  Run 'where am I' { git branch --show-current; git log --oneline -3; git status --short }
  if ($fix) { mkdir "$env:GITHUB_WORKSPACE\out" -Force | Out-Null; Copy-Item package.json, package-lock.json, tests, js -Destination "$env:GITHUB_WORKSPACE\out" -Recurse }
}

Say "LAB 12-13 node commands (no package.json)"
$w = "$env:RUNNER_TEMP\api"; mkdir "$w\js", "$w\data" -Force | Out-Null; Set-Location $w
Run 'step 3 curl.exe (variant 5 command from the lab)' { curl.exe -s -D - -o data/sample.json -H "Origin: https://olena-dev.github.io" "https://openlibrary.org/search.json?q=coffee&limit=10" }
Put 'data\empty.json' '{"docs":[]}'
Run 'step 7 sample' { node -e "JSON.parse(require('fs').readFileSync('data/sample.json','utf8'))" }
Run 'step 7 empty' { node -e "JSON.parse(require('fs').readFileSync('data/empty.json','utf8'))" }
Put 'js\source.js' "export function buildUrl(v) { return v; }`nexport function toItems(j) { return j; }`n"
Run 'step 12 import' { node -e "import('./js/source.js').then((m) => console.log(Object.keys(m)))" }

Say "LAB 12-13 services (status, type, CORS, list size)"
Put 'probe.js' @'
const t = require("fs").readFileSync("b.json", "utf8");
let j; try { j = JSON.parse(t) } catch { console.log("NOT JSON", t.slice(0, 120)); process.exit() }
const key = ["docs", "data", "items", "features", "results"].find((k) => Array.isArray(j[k]));
const list = Array.isArray(j) ? j : key ? j[key] : j.daily ? j.daily.time : null;
console.log(Array.isArray(j) ? "array" : "object " + Object.keys(j).join(","), "| list", key ?? "", list ? list.length : "none", "|", JSON.stringify(list?.[0] ?? j).slice(0, 220));
'@
$u = @(
 @(1,'https://bank.gov.ua/NBUStatService/v1/statdirectory/exchangenew?json'),
 @(1,'https://bank.gov.ua/NBUStatService/v1/statdirectory/exchangenew?json&valcode=USD'),
 @(2,'https://api.frankfurter.dev/v2/rates?base=EUR&quotes=USD,EUR,GBP,PLN,CHF,CZK'),
 @(2,'https://api.frankfurter.dev/v2/rates?base=GBP&quotes=USD,EUR,GBP,PLN,CHF,CZK'),
 @(3,'https://api.open-meteo.com/v1/forecast?latitude=50.45&longitude=30.52&timezone=auto&daily=temperature_2m_max,temperature_2m_min,precipitation_sum'),
 @(4,'https://geocoding-api.open-meteo.com/v1/search?name=Berlin&count=10&language=uk'),
 @(4,'https://geocoding-api.open-meteo.com/v1/search?name=q&count=10&language=uk'),
 @(5,'https://openlibrary.org/search.json?q=coffee&limit=10&fields=key,title,author_name,first_publish_year'),
 @(5,'https://openlibrary.org/search.json?q=zzzqqqxxx&limit=10&fields=key,title,author_name,first_publish_year'),
 @(6,'https://api.artic.edu/api/v1/artworks/search?q=cat&limit=10&fields=id,title,artist_title,date_display'),
 @(6,'https://api.artic.edu/api/v1/artworks/search?q=zzzqqqxxx&limit=10&fields=id,title,artist_title,date_display'),
 @(7,'https://api.github.com/search/repositories?q=topic:css&sort=stars&per_page=10'),
 @(7,'https://api.github.com/search/repositories?q=zzzqqqxxx&sort=stars&per_page=10'),
 @(8,'https://earthquake.usgs.gov/fdsnws/event/1/query?format=geojson&limit=10&orderby=time&minmagnitude=4.5'),
 @(8,'https://earthquake.usgs.gov/fdsnws/event/1/query?format=geojson&limit=10&orderby=time&minmagnitude=10'),
 @(9,'https://pokeapi.co/api/v2/pokemon?limit=10&offset=0'),
 @(9,'https://pokeapi.co/api/v2/pokemon?limit=10&offset=100000'),
 @(10,'https://api.github.com/orgs/mdn/repos?sort=updated&per_page=10'),
 @(10,'https://api.github.com/orgs/whatwg/repos?sort=updated&per_page=10'))
foreach ($p in $u) {
  "`n-- v$($p[0]) $($p[1])"
  Remove-Item b.json -ErrorAction SilentlyContinue
  curl.exe -s -m 20 -D h.txt -o b.json -H "Origin: https://olena-dev.github.io" $p[1]
  Get-Content h.txt | Where-Object { $_ -match '^(HTTP/|content-type|access-control-allow-origin)' }
  node probe.js
}

Say "http-server"
$s = "$env:RUNNER_TEMP\site"; mkdir $s -Force | Out-Null; Set-Location $s; Put 'index.html' "<!doctype html>`n"
$p = Start-Process cmd.exe -ArgumentList '/c','npx.cmd http-server@latest -c-1 > ..\srv.txt 2>&1' -PassThru
Start-Sleep 25
curl.exe -s -I http://localhost:8080/index.html | Select-Object -First 3
Get-Content ..\srv.txt
taskkill /T /F /PID $p.Id | Out-Null
exit 0
