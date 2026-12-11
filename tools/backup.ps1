# 把整個專案備份到外接硬碟（預設 H:\AI-backup\競賽網頁）。
# 用 robocopy 增量複製：只搬新增或變動的檔案，第二次以後通常幾秒到幾分鐘。
# 來源刪掉的檔案在備份裡「不會」跟著刪（防止誤刪連帶清掉備份）；要真正鏡像請加 -Mirror。
#
# 用法（在專案根目錄）：
#   powershell -ExecutionPolicy Bypass -File tools\backup.ps1            # 備份
#   powershell -ExecutionPolicy Bypass -File tools\backup.ps1 -Check     # 只檢查是否同步，不複製
#   powershell -ExecutionPolicy Bypass -File tools\backup.ps1 -Mirror    # 備份並刪掉備份中來源已不存在的檔案
param(
  [string]$Dest = 'H:\AI-backup\競賽網頁',
  [switch]$Check,
  [switch]$Mirror
)

$ErrorActionPreference = 'Stop'
$Src = Split-Path -Parent $PSScriptRoot
if (-not (Test-Path (Split-Path -Qualifier $Dest))) { Write-Error "找不到備份磁碟 $(Split-Path -Qualifier $Dest)，請確認外接硬碟已接上。"; exit 2 }
New-Item -ItemType Directory -Force $Dest | Out-Null

$opts = @('/E', '/COPY:DAT', '/DCOPY:DAT', '/R:1', '/W:1', '/XJ', '/MT:8',
          '/NP', '/NDL', '/NJH', '/XD', '__pycache__', '/XF', '_上次備份.txt')
if ($Mirror) { $opts += '/PURGE' }
if ($Check)  { $opts += @('/L', '/X') }   # /L 只列出不複製；/X 一併列出備份多出的檔案

$log = Join-Path $env:TEMP 'competition-site-backup.log'
& robocopy $Src $Dest @opts "/UNILOG:$log" | Out-Null
$code = $LASTEXITCODE   # robocopy：0 無變動、1 有複製、2 有多餘檔、>=8 失敗

$lines   = Get-Content $log -Encoding Unicode
$changed = @($lines | Where-Object { $_ -match '^\s*(New File|Newer|Older|Changed|\*EXTRA File)' })
$summary = $lines | Where-Object { $_ -match '^\s*(Files|Bytes|檔案|位元組)\s*:' }

if ($code -ge 8) { Write-Host "備份失敗（robocopy 代碼 $code），詳見 $log"; exit $code }

$now = Get-Date -Format 'yyyy-MM-dd HH:mm'
if ($Check) {
  $diff = @($changed | Where-Object { $_ -notmatch 'EXTRA' })
  $extra = @($changed | Where-Object { $_ -match 'EXTRA' })
  Write-Host "[$now] 同步檢查：$($diff.Count) 個檔案待備份，備份端多 $($extra.Count) 個來源已刪的檔案。"
  $diff | Select-Object -First 20 | ForEach-Object { Write-Host "  待備份 $($_.Trim())" }
  if ($diff.Count -gt 20) { Write-Host "  ……其餘見 $log" }
  if ($diff.Count -gt 0) { exit 1 } else { exit 0 }
}

$summary | ForEach-Object { Write-Host $_.Trim() }
$stamp = Join-Path $Dest '_上次備份.txt'
"上次備份：$now`r`n來源：$Src`r`n本次複製或更新：$(@($changed | Where-Object { $_ -notmatch 'EXTRA' }).Count) 個檔案" |
  Set-Content -Encoding utf8 $stamp
Write-Host "[$now] 備份完成 → $Dest"
exit 0
