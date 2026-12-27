# 執行過程完整指令與結果紀錄（executionA）

- **日期**：2026-12-23
- **工作目錄**：`D:\A130E106_AGY`
- **作業系統 / Shell**：Windows / Windows PowerShell 5.1
- **主要任務**：
  1. 安裝 `google-colab-cli` 至 `D:\A130E106_AGY`
  2. 盤點本機已安裝的 Python 套件、目錄與執行檔位置
  3. 將套件清單輸出為 `.md` 檔（[python_packages.md](file:///D:/A130E106_AGY/python_packages.md)）
  4. 整理完整執行紀錄為本檔（`executionA.md`）

---

## 步驟 1：檢查已安裝的套件管理工具

**指令：**
```powershell
Get-Command python, python3, pip, uv, node, npm, winget, git -ErrorAction SilentlyContinue | Select-Object Name, Source, Version | Format-Table -AutoSize
```

**Exit Code：** `1`

**輸出結果：**
```text
Name        Source                                                               Version
----        ------                                                               -------
python.exe  C:\Users\KSU\AppData\Local\Programs\Python\Python310\python.exe      3.10.6150.1013
python3.exe C:\Users\KSU\AppData\Local\Microsoft\WindowsApps\python3.exe         0.0.0.0
pip.exe     C:\Users\KSU\AppData\Local\Programs\Python\Python310\Scripts\pip.exe 0.0.0.0
winget.exe  C:\Users\KSU\AppData\Local\Microsoft\WindowsApps\winget.exe          0.0.0.0
git.exe     C:\Program Files\Git\cmd\git.exe                                     2.39.2.1
```

---

## 步驟 2：檢查 WSL 與 Python 版本（使用者拒絕執行）

**指令：**
```powershell
wsl --list --verbose; Write-Output "---"; py --list 2>&1; Write-Output "---"; wsl --status 2>&1
```

**狀態：** 使用者拒絕授權執行此指令，未執行且未再重複嘗試。

---

## 步驟 3：檢視工作目錄 `D:\A130E106_AGY` 內容

**指令：**
```powershell
Get-ChildItem -Path "D:\A130E106_AGY" -Force | Select-Object Name, Mode, Length
```

**Exit Code：** `0`

**輸出結果：**
```text
Name           Mode      Length
----           ----      ------
agy.exe        -a---- 333421112
creditcard.csv -a---- 150828752
install.ps1    -a----      7165
```

---

## 步驟 4：查詢 PyPI 上 `google-colab-cli` 的套件資訊

**指令：**
```powershell
$pkg = Invoke-RestMethod -Uri "https://pypi.org/pypi/google-colab-cli/json"
[PSCustomObject]@{
    Name = $pkg.info.name
    Version = $pkg.info.version
    RequiresPython = $pkg.info.requires_python
    Summary = $pkg.info.summary
    RequiresDist = ($pkg.info.requires_dist -join "; ")
    Classifiers = ($pkg.info.classifiers -join "; ")
    HomePage = $pkg.info.project_urls.Homepage
} | Format-List
```

**Exit Code：** `0`

**輸出結果：**
```text
Name           : google-colab-cli
Version        : 0.8.1
RequiresPython : >=3.12
Summary        : CLI for interacting with Colab.
RequiresDist   : click>=8.0; filelock>=3.29.2; google-auth-oauthlib>=1.3.0; google-auth>=2.49.1; html2text>=2024.2.26; jupyter-kernel-client==0.9.0; keyring>=25.7.0; nbformat>=5.10.4; packaging>=24.0; prompt-toolkit>=3.0.52; pydantic>=2.12.5; pygments>=2.19.2; requests>=2.32.5; rich>=14.3.3; typer>=0.24.1; typing-extensions>=4.0; websocket-client>=1.6
Classifiers    : Intended Audience :: Developers; Intended Audience :: Science/Research; Operating System :: OS Independent; Programming Language :: Python; Programming Language :: Python :: 3; Topic :: Scientific/Engineering; Topic :: Software Development
HomePage       : https://github.com/googlecolab/google-colab-cli
```

---

## 步驟 5：讀取 `google-colab-cli` PyPI 說明文件前 2500 字元

**指令：**
```powershell
$pkg = Invoke-RestMethod -Uri "https://pypi.org/pypi/google-colab-cli/json"
$pkg.info.description.Substring(0, [Math]::Min(2500, $pkg.info.description.Length))
```

**Exit Code：** `0`

**輸出結果：**
````text
# Colab CLI

A command-line interface for Google Colab. Provision high-performance CPU, GPU, and TPU runtimes, execute local code, manage remote files, and orchestrate automated cloud pipelines â€” directly from your terminal.

Designed to support seamless developer productivity, headless automation, and AI agent integrations.

[Demo](https://github.com/user-attachments/assets/656226a9-af13-4fdb-8eda-d7de747336a2)

> [!NOTE]
> **Platform support:** the Colab CLI currently supports **Linux and macOS** only. Windows is not supported at this time.

> [!TIP]
> Looking for in-notebook, interactive agent-assisted coding instead of a terminal workflow? See the [Colab MCP Server](https://github.com/googlecolab/colab-mcp).

---

## Key Features

* **Instant VM Provisioning:** Spin up CPU, GPU (T4, L4, G4, H100, A100), or TPU (v5e1, v6e1) runtimes in seconds.
* **Robust Code Execution:** Run local Python scripts, Jupyter Notebooks (`.ipynb`), or piped `stdin` code; launch interactive REPLs or SSH shells (`colab ssh`).
* **Ephemeral Job Runner (`colab run`):** Provision a fresh VM, execute a local script with forwarded arguments, retrieve output files, and automatically tear down the runtime in a single command.
* **Activity-Based Liveness:** Sessions stay alive as long as the kernel is active, with the Colab backend automatically maintaining liveness.
* **Seamless Workspace Automation:** Mount Google Drive, authenticate Google Cloud Platform (GCP) credentials, and install dependencies with high-performance `uv` package management.
* **State & Log Archival:** Inspect local session states or export interactive history logs to standard Jupyter Notebooks, Markdown, or structured JSONL.

---

## Installation

Install the package using `uv` (recommended) or standard `pip`:

```bash
# Using uv (recommended)
uv tool install google-colab-cli

# Using pip
pip install google-colab-cli
```

---

## Quick Start

Run a CPU-based VM runtime, execute some code, and clean up:

```bash
# 1. Provision a new session
colab new

# 2. Execute code from stdin
echo 'print("Hello from Google Colab!")' | colab exec

# 3. Stop and release the VM resource
colab stop
```

> [!NOTE]
> When only one session is active, you can omit the `-s, --session` option;
> the CLI automatically knows it.


---

## Command Index

Run `colab <command> --help` to view specific options, defaults, and detailed help.

### Session Management
| Command | Description |
| --- | --- |
| `colab new [-s NAME] [--gpu GPU] [
````

---

## 步驟 6：檢查既有 Python 安裝與其他管理工具

**指令：**
```powershell
Get-ChildItem -Path "C:\Users\KSU\AppData\Local\Programs\Python" -ErrorAction SilentlyContinue | Select-Object Name, FullName; Get-Command py, conda, mamba, poetry, pipx -ErrorAction SilentlyContinue | Select-Object Name, Source
```

**Exit Code：** `1`

**輸出結果：**
```text
Name      FullName
----      --------
Python310 C:\Users\KSU\AppData\Local\Programs\Python\Python310
py.exe
```

---

## 步驟 7：以 `py -0p` 檢查已註冊的 Python 與 D 槽剩餘空間

**指令：**
```powershell
py -0p; Get-PSDrive D | Select-Object Name, @{N='FreeGB';E={[math]::Round($_.Free/1GB,2)}}
```

**Exit Code：** `0`

**輸出結果：**
```text
Installed Pythons found by C:\Windows\py.exe Launcher for Windows *


 -3.10-64       C:\Users\KSU\AppData\Local\Programs\Python\Python310\python.exe
Name FreeGB
---- ------
D    917.31
```

---

## 步驟 8：下載 `uv` 並安裝獨立 Python 3.12 到 `D:\A130E106_AGY\google-colab-cli`

**指令：**
```powershell
$ErrorActionPreference = "Stop"
$baseDir = "D:\A130E106_AGY\google-colab-cli"
$toolsDir = Join-Path $baseDir "tools"
$pythonDir = Join-Path $baseDir "python"
$cacheDir = Join-Path $baseDir ".uv-cache"
$zipPath = Join-Path $toolsDir "uv.zip"

New-Item -ItemType Directory -Force -Path $toolsDir, $pythonDir, $cacheDir | Out-Null

$arch = $env:PROCESSOR_ARCHITECTURE
Write-Host "Architecture: $arch"
if ($arch -eq "ARM64") {
    $uvUrl = "https://github.com/astral-sh/uv/releases/latest/download/uv-aarch64-pc-windows-msvc.zip"
} else {
    $uvUrl = "https://github.com/astral-sh/uv/releases/latest/download/uv-x86_64-pc-windows-msvc.zip"
}

Write-Host "Downloading uv from $uvUrl ..."
Invoke-WebRequest -Uri $uvUrl -OutFile $zipPath -UseBasicParsing
Expand-Archive -Path $zipPath -DestinationPath $toolsDir -Force
Remove-Item -Path $zipPath -Force

$uvExe = Join-Path $toolsDir "uv.exe"
& $uvExe --version

$env:UV_PYTHON_INSTALL_DIR = $pythonDir
$env:UV_CACHE_DIR = $cacheDir

Write-Host "Installing Python 3.12 into $pythonDir ..."
& $uvExe python install 3.12
& $uvExe python find 3.12
```

**Exit Code：** `0`（耗時 17s）

**輸出結果：**
```text
Architecture: AMD64
Downloading uv from https://github.com/astral-sh/uv/releases/latest/download/uv-x86_64-pc-windows-msvc.zip ...
uv 0.14.0 (5fa93ac02 2026-12-17 x86_64-pc-windows-msvc)
Installing Python 3.12 into D:\A130E106_AGY\google-colab-cli\python ...
Downloading cpython-3.12.16-windows-x86_64-none (download) (21.4MiB)
 Downloaded cpython-3.12.16-windows-x86_64-none (download)
Installed Python 3.12.16 in 2.91s
 + cpython-3.12.16-windows-x86_64-none (python3.12.exe)
warning: `C:\Users\KSU\.local\bin` is not on your PATH
  hint: To use installed Python executables, run `$env:PATH = "C:\Users\KSU\.local\bin;$env:PATH"` or `uv python update-shell`
D:\A130E106_AGY\google-colab-cli\python\cpython-3.12-windows-x86_64-none\python.exe
```

---

## 步驟 9：建立虛擬環境 `.venv` 並安裝 `google-colab-cli`

**指令：**
```powershell
$ErrorActionPreference = "Stop"
$baseDir = "D:\A130E106_AGY\google-colab-cli"
$uvExe = Join-Path $baseDir "tools\uv.exe"
$venvDir = Join-Path $baseDir ".venv"
$env:UV_PYTHON_INSTALL_DIR = Join-Path $baseDir "python"
$env:UV_CACHE_DIR = Join-Path $baseDir ".uv-cache"

Write-Host "Creating virtual environment at $venvDir ..."
& $uvExe venv $venvDir --python 3.12

$venvPython = Join-Path $venvDir "Scripts\python.exe"
Write-Host "Installing google-colab-cli ..."
& $uvExe pip install --python $venvPython google-colab-cli

Write-Host "Installed package info:"
& $uvExe pip show --python $venvPython google-colab-cli
```

**Exit Code：** `0`（耗時 19s）

**輸出結果：**
```text
Creating virtual environment at D:\A130E106_AGY\google-colab-cli\.venv ...
Using CPython 3.12.16
Creating virtual environment at: google-colab-cli\.venv
Activate with: google-colab-cli\.venv\Scripts\activate
Installing google-colab-cli ...
Using Python 3.12.16 environment at: google-colab-cli\.venv
Resolved 68 packages in 1.38s
Downloading pydantic-core (2.2MiB)
Downloading pygments (1.2MiB)
Downloading cryptography (3.8MiB)
Downloading jedi (4.7MiB)
 Downloaded pydantic-core
 Downloaded pygments
 Downloaded cryptography
 Downloaded jedi
Prepared 68 packages in 10.85s
Installed 68 packages in 6.16s
 + annotated-doc==0.0.7
 + annotated-types==0.8.0
 + asttokens==3.0.2
 + attrs==26.1.0
 + certifi==2026.11.20
 + cffi==2.1.1
 + charset-normalizer==3.5.3
 + click==8.5.1
 + colorama==0.4.6
 + cryptography==51.0.1
 + executing==2.3.0
 + fastjsonschema==2.22.3
 + filelock==4.7.0
 + google-auth==2.63.7
 + google-auth-oauthlib==1.6.0
 + google-colab-cli==0.8.1
 + html2text==2025.4.15
 + idna==3.22
 + ipython==9.19.1
 + ipython-pygments-lexers==1.2.0
 + jaraco-classes==3.4.0
 + jaraco-context==6.1.2
 + jaraco-functools==4.6.0
 + jedi==0.20.2
 + jsonschema==4.26.0
 + jsonschema-specifications==2025.9.1
 + jupyter-client==8.10.0
 + jupyter-core==5.9.1
 + jupyter-kernel-client==0.9.0
 + jupyter-mimetypes==0.3.0
 + keyring==25.7.0
 + markdown-it-py==4.4.0
 + matplotlib-inline==0.2.2
 + mdurl==0.1.2
 + more-itertools==11.2.1
 + nbformat==5.11.1
 + oauthlib==4.0.1
 + packaging==26.4
 + parso==0.8.8
 + platformdirs==4.16.0
 + prompt-toolkit==3.0.53
 + psutil==7.2.2
 + pure-eval==0.2.4
 + pyasn1==0.6.5
 + pyasn1-modules==0.4.2
 + pycparser==3.12
 + pydantic==2.14.4
 + pydantic-core==2.50.5
 + pygments==2.21.1
 + python-dateutil==4.0.0
 + pywin32-ctypes==0.2.3
 + pyzmq==27.3.0
 + referencing==0.37.0
 + requests==2.34.2
 + requests-oauthlib==2.0.0
 + rich==15.0.0
 + rpds-py==2026.9.1
 + shellingham==1.5.4
 + stack-data==0.6.3
 + tornado==6.6.2
 + traitlets==5.16.1
 + typer==0.29.5
 + typing-extensions==4.16.0
 + typing-inspection==0.4.5
 + tzdata==2026.6
 + urllib3==2.8.1
 + wcwidth==0.9.6
 + websocket-client==1.9.2
Installed package info:
Using Python 3.12.16 environment at: google-colab-cli\.venv
Name: google-colab-cli
Version: 0.8.1
Location: D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages
Requires: click, filelock, google-auth, google-auth-oauthlib, html2text, jupyter-kernel-client, keyring, nbformat, packaging, prompt-toolkit, pydantic, pygments, requests, rich, typer, typing-extensions, websocket-client
Required-by:
```

---

## 步驟 10：驗證 `colab.exe --help`

**指令：**
```powershell
$colab = "D:\A130E106_AGY\google-colab-cli\.venv\Scripts\colab.exe"
Write-Host "Checking executable: $colab"
Test-Path $colab
& $colab --help
```

**Exit Code：** `0`

**輸出結果：**
```text
Checking executable: D:\A130E106_AGY\google-colab-cli\.venv\Scripts\colab.exe
True

 Usage: colab [OPTIONS] COMMAND [ARGS]...

 Colab CLI

┌─ Options ───────────────────────────────────────────────────────────────────┐
│ --client-oauth-co…  -c                     <str>         Path to client     │
│                                                          OAuth config JSON  │
│                                                          file               │
│                                                          [default:          │
│                                                          C:\Users\KSU/.col… │
│ --config                                   <str>         Path to session    │
│                                                          state file         │
│                                                          (~/.config/colab-… │
│ --logtostderr                              <bool>        Log all output to  │
│                                                          stderr             │
│ --auth                                     <oauth2|adc>  Authentication     │
│                                                          strategy to use:   │
│                                                          'oauth2' (public   │
│                                                          InstalledAppFlow), │
│                                                          or 'adc'           │
│                                                          (Application       │
│                                                          Default            │
│                                                          Credentials).      │
│                                                          [default: oauth2]  │
│ --public-api            --no-public-api    <bool>        Use the Colab      │
│                                                          Public API         │
│                                                          (colaboratory.goo… │
│                                                          instead of the     │
│                                                          legacy tunnel API. │
│                                                          [env var:          │
│                                                          COLAB_CLI_PUBLIC_… │
│ --install-complet…                         <bool>        Install completion │
│                                                          for the current    │
│                                                          shell.             │
│ --show-completion                          <bool>        Show completion    │
│                                                          for the current    │
│                                                          shell, to copy it  │
│                                                          or customize the   │
│                                                          installation.      │
│ --help              -h                     <bool>        Show this message  │
│                                                          and exit.          │
└─────────────────────────────────────────────────────────────────────────────┘
┌─ Commands ──────────────────────────────────────────────────────────────────┐
│ download        Download a file from a session                              │
│ drivemount      Mount Google Drive at path                                  │
│ edit            Edit a file on a running Colab session                      │
│ exec            Execute code in a session                                   │
│ help            Show help for a command.                                    │
│ install         Install python packages on the VM                           │
│ log             Manage and view session history logs                        │
│ logout          Sign out by clearing the local OAuth2 token                 │
│ ls              List files in a session                                     │
│ new             Create a new session                                        │
│ pay             Open the Colab signup page to manage compute units          │
│ readme          Print the bundled README.md file                            │
│ repl            Start an interactive REPL                                   │
│ restart-kernel  Restart a session's kernel                                  │
│ rm              Remove a remote file                                        │
│ run             Run a Python script on a fresh Colab VM, then release the   │
│                 VM                                                          │
│ sessions        List all active sessions                                    │
│ skill           Print the bundled SKILL.md file                             │
│ ssh             Connect to a Colab runtime via SSH.                         │
│ status          Show session status                                         │
│ stop            Stop a session, or all sessions with --all                  │
│ update          Check for latest version and print if an update is          │
│                 available                                                   │
│ upload          Upload a file to a session                                  │
│ url             Print a browser URL that connects to an existing session.   │
│ usage           Show account compute-unit usage rate and balance            │
│ version         Show the version of the Colab CLI                           │
└─────────────────────────────────────────────────────────────────────────────┘
```

---

## 步驟 11：檢查版本並掃描 POSIX 專用模組引用

**指令：**
```powershell
$colab = "D:\A130E106_AGY\google-colab-cli\.venv\Scripts\colab.exe"
& $colab version
Write-Host "--- Checking POSIX-only module references in installed package ---"
$pkgDir = "D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages\colab_cli"
if (Test-Path $pkgDir) {
    Select-String -Path "$pkgDir\*.py" -Pattern "\b(termios|fcntl|tty|pty|msvcrt|win32)\b" | Select-Object Filename, LineNumber, Line | Format-Table -AutoSize
} else {
    Get-ChildItem "D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages" -Directory | Where-Object { $_.Name -like "*colab*" } | Select-Object Name
}
```

**Exit Code：** `0`

**輸出結果：**
```text
Version: 0.8.1
--- Checking POSIX-only module references in installed package ---

Filename LineNumber Line
-------- ---------- ----
state.py         84         # writers -- the cross-platform equivalent of fcntl LOCK_SH/LOCK_EX.
utils.py         69     No-op when stdout is not a TTY: the escape sequence is meaningless to a
```

---

## 步驟 12：建立快捷啟動腳本 `D:\A130E106_AGY\colab.cmd` 並測試

**建立檔案：** `D:\A130E106_AGY\colab.cmd`
```bat
@echo off
"%~dp0google-colab-cli\.venv\Scripts\colab.exe" %*
```

**測試指令：**
```powershell
D:\A130E106_AGY\colab.cmd version
```

**Exit Code：** `0`

**輸出結果：**
```text
Version: 0.8.1
```

---

## 步驟 13：盤點本機所有 Python 環境、已安裝套件目錄與執行檔位置

**指令：**
```powershell
$envs = @(
    @{ Name = "系統 Python 3.10"; Py = "C:\Users\KSU\AppData\Local\Programs\Python\Python310\python.exe" },
    @{ Name = "google-colab-cli 獨立 venv (Python 3.12)"; Py = "D:\A130E106_AGY\google-colab-cli\.venv\Scripts\python.exe" },
    @{ Name = "google-colab-cli 基底 Python 3.12"; Py = "D:\A130E106_AGY\google-colab-cli\python\cpython-3.12-windows-x86_64-none\python.exe" }
)

$pyScript = @'
import sys, os, json, site
from importlib import metadata
from pathlib import Path

info = {
    "executable": sys.executable,
    "prefix": sys.prefix,
    "version": sys.version.split()[0],
    "site_packages": [],
    "scripts_dir": None,
    "packages": []
}

try:
    sps = site.getsitepackages()
except Exception:
    sps = []
try:
    usp = site.getusersitepackages()
    if usp and usp not in sps:
        sps.append(usp)
except Exception:
    pass
info["site_packages"] = [p for p in sps if os.path.isdir(p)]

scripts = os.path.join(sys.prefix, "Scripts")
if os.path.isdir(scripts):
    info["scripts_dir"] = scripts
user_scripts = os.path.join(os.path.dirname(site.getusersitepackages()), "Scripts") if hasattr(site, "getusersitepackages") else None
if user_scripts and os.path.isdir(user_scripts) and user_scripts != scripts:
    info["user_scripts_dir"] = user_scripts

seen = {}
for dist in sorted(metadata.distributions(), key=lambda d: (d.metadata.get("Name") or "").lower()):
    name = dist.metadata.get("Name") or dist._path.name
    ver = dist.version
    key = name.lower()
    if key in seen:
        continue
    seen[key] = True
    loc = str(dist._path.parent)
    exes = []
    if dist.entry_points:
        for ep in dist.entry_points:
            if ep.group == "console_scripts":
                for cand_dir in [info.get("scripts_dir"), info.get("user_scripts_dir")]:
                    if cand_dir:
                        exe = os.path.join(cand_dir, ep.name + ".exe")
                        if os.path.isfile(exe):
                            exes.append(exe)
                        elif os.path.isfile(os.path.join(cand_dir, ep.name)):
                            exes.append(os.path.join(cand_dir, ep.name))
    # Also check RECORD for Scripts/ files (e.g., pip, wheel, f2py)
    if not exes and dist.files:
        for f in dist.files:
            fs = str(f).replace("\\", "/")
            if "/Scripts/" in fs or fs.startswith("../Scripts/") or fs.startswith("..\\Scripts\\"):
                try:
                    full = str(dist.locate_file(f).resolve())
                    if os.path.isfile(full) and full not in exes:
                        exes.append(full)
                except Exception:
                    pass
    info["packages"].append({
        "name": name,
        "version": ver,
        "location": loc,
        "executables": sorted(set(exes))
    })

print(json.dumps(info, ensure_ascii=False))
'@

$results = @()
foreach ($e in $envs) {
    if (Test-Path $e.Py) {
        $json = $pyScript | & $e.Py -
        $obj = $json | ConvertFrom-Json
        $results += [PSCustomObject]@{
            EnvName = $e.Name
            Data = $obj
        }
    }
}

$outFile = "C:\Users\KSU\.gemini\antigravity-cli\brain\6cb5f124-68d6-419b-95ff-74b4b74cfa05\scratch\py_envs.json"
New-Item -ItemType Directory -Force -Path (Split-Path $outFile) | Out-Null
$results | ConvertTo-Json -Depth 6 | Set-Content -Path $outFile -Encoding UTF8

# Print summary
foreach ($r in $results) {
    $d = $r.Data
    Write-Host "=== $($r.EnvName) ==="
    Write-Host "Python Exe : $($d.executable) (v$($d.version))"
    Write-Host "Site-Pkgs  : $($d.site_packages -join '; ')"
    Write-Host "Scripts Dir: $($d.scripts_dir)"
    if ($d.user_scripts_dir) { Write-Host "UserScripts: $($d.user_scripts_dir)" }
    Write-Host "Pkg Count  : $($d.packages.Count)"
    $d.packages | ForEach-Object {
        $exeStr = if ($_.executables.Count -gt 0) { " | EXE: " + ($_.executables -join ", ") } else { "" }
        Write-Host ("  - {0} ({1}) | DIR: {2}{3}" -f $_.name, $_.version, $_.location, $exeStr)
    }
    Write-Host ""
}

# Check for other common Python locations
Write-Host "=== Other Python checks ==="
Get-Command python, python3, py -All -ErrorAction SilentlyContinue | Select-Object Name, Source | Format-Table -AutoSize
$otherDirs = @("$env:USERPROFILE\anaconda3", "$env:USERPROFILE\miniconda3", "$env:LOCALAPPDATA\uv", "C:\Python*", "C:\ProgramData\Anaconda3", "C:\ProgramData\Miniconda3")
foreach ($p in $otherDirs) {
    Get-Item $p -ErrorAction SilentlyContinue | Select-Object FullName
}
```

**Exit Code：** `1`

**輸出結果：**
```text
=== 系統 Python 3.10 ===
Python Exe : C:\Users\KSU\AppData\Local\Programs\Python\Python310\python.exe (v3.10.6)
Site-Pkgs  : C:\Users\KSU\AppData\Local\Programs\Python\Python310; C:\Users\KSU\AppData\Local\Programs\Python\Python310\lib\site-packages
Scripts Dir: C:\Users\KSU\AppData\Local\Programs\Python\Python310\Scripts
Pkg Count  : 2
  - pip (22.2.1) | DIR: C:\Users\KSU\AppData\Local\Programs\Python\Python310\lib\site-packages | EXE: C:\Users\KSU\AppData\Local\Programs\Python\Python310\Scripts\pip.exe, C:\Users\KSU\AppData\Local\Programs\Python\Python310\Scripts\pip3.exe
  - setuptools (63.2.0) | DIR: C:\Users\KSU\AppData\Local\Programs\Python\Python310\lib\site-packages

=== google-colab-cli 獨立 venv (Python 3.12) ===
Python Exe : D:\A130E106_AGY\google-colab-cli\.venv\Scripts\python.exe (v3.12.16)
Site-Pkgs  : D:\A130E106_AGY\google-colab-cli\.venv; D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages
Scripts Dir: D:\A130E106_AGY\google-colab-cli\.venv\Scripts
Pkg Count  : 68
  - annotated-doc (0.0.7) | DIR: D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages
  - annotated-types (0.8.0) | DIR: D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages
  - asttokens (3.0.2) | DIR: D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages
  - attrs (26.1.0) | DIR: D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages
  - certifi (2026.11.20) | DIR: D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages
  - cffi (2.1.1) | DIR: D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages | EXE: D:\A130E106_AGY\google-colab-cli\.venv\Scripts\cffi-gen-src.exe
  - charset-normalizer (3.5.3) | DIR: D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages | EXE: D:\A130E106_AGY\google-colab-cli\.venv\Scripts\normalizer.exe
  - click (8.5.1) | DIR: D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages
  - colorama (0.4.6) | DIR: D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages
  - cryptography (51.0.1) | DIR: D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages
  - executing (2.3.0) | DIR: D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages
  - fastjsonschema (2.22.3) | DIR: D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages
  - filelock (4.7.0) | DIR: D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages
  - google-auth (2.63.7) | DIR: D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages
  - google-auth-oauthlib (1.6.0) | DIR: D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages | EXE: D:\A130E106_AGY\google-colab-cli\.venv\Scripts\google-oauthlib-tool.exe
  - google-colab-cli (0.8.1) | DIR: D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages | EXE: D:\A130E106_AGY\google-colab-cli\.venv\Scripts\colab.exe
  - html2text (2025.4.15) | DIR: D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages | EXE: D:\A130E106_AGY\google-colab-cli\.venv\Scripts\html2text.exe
  - idna (3.22) | DIR: D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages | EXE: D:\A130E106_AGY\google-colab-cli\.venv\Scripts\idna.exe
  - ipython (9.19.1) | DIR: D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages | EXE: D:\A130E106_AGY\google-colab-cli\.venv\Scripts\ipython.exe, D:\A130E106_AGY\google-colab-cli\.venv\Scripts\ipython3.exe
  - ipython_pygments_lexers (1.2.0) | DIR: D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages
  - jaraco.classes (3.4.0) | DIR: D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages
  - jaraco.context (6.1.2) | DIR: D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages
  - jaraco.functools (4.6.0) | DIR: D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages
  - jedi (0.20.2) | DIR: D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages
  - jsonschema (4.26.0) | DIR: D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages | EXE: D:\A130E106_AGY\google-colab-cli\.venv\Scripts\jsonschema.exe
  - jsonschema-specifications (2025.9.1) | DIR: D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages
  - jupyter-mimetypes (0.3.0) | DIR: D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages
  - jupyter_client (8.10.0) | DIR: D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages | EXE: D:\A130E106_AGY\google-colab-cli\.venv\Scripts\jupyter-kernel.exe, D:\A130E106_AGY\google-colab-cli\.venv\Scripts\jupyter-kernelspec.exe, D:\A130E106_AGY\google-colab-cli\.venv\Scripts\jupyter-run.exe
  - jupyter_core (5.9.1) | DIR: D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages | EXE: D:\A130E106_AGY\google-colab-cli\.venv\Scripts\jupyter-migrate.exe, D:\A130E106_AGY\google-colab-cli\.venv\Scripts\jupyter-troubleshoot.exe, D:\A130E106_AGY\google-colab-cli\.venv\Scripts\jupyter.exe
  - jupyter_kernel_client (0.9.0) | DIR: D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages | EXE: D:\A130E106_AGY\google-colab-cli\.venv\Scripts\jupyter-konsole.exe
  - keyring (25.7.0) | DIR: D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages | EXE: D:\A130E106_AGY\google-colab-cli\.venv\Scripts\keyring.exe
  - markdown-it-py (4.4.0) | DIR: D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages | EXE: D:\A130E106_AGY\google-colab-cli\.venv\Scripts\markdown-it.exe
  - matplotlib-inline (0.2.2) | DIR: D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages
  - mdurl (0.1.2) | DIR: D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages
  - more-itertools (11.2.1) | DIR: D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages
  - nbformat (5.11.1) | DIR: D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages | EXE: D:\A130E106_AGY\google-colab-cli\.venv\Scripts\jupyter-trust.exe
  - oauthlib (4.0.1) | DIR: D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages
  - packaging (26.4) | DIR: D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages
  - parso (0.8.8) | DIR: D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages
  - platformdirs (4.16.0) | DIR: D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages
  - prompt_toolkit (3.0.53) | DIR: D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages
  - psutil (7.2.2) | DIR: D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages
  - pure_eval (0.2.4) | DIR: D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages
  - pyasn1 (0.6.5) | DIR: D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages
  - pyasn1_modules (0.4.2) | DIR: D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages
  - pycparser (3.12) | DIR: D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages
  - pydantic (2.14.4) | DIR: D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages
  - pydantic_core (2.50.5) | DIR: D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages
  - Pygments (2.21.1) | DIR: D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages | EXE: D:\A130E106_AGY\google-colab-cli\.venv\Scripts\pygmentize.exe
  - python-dateutil (4.0.0) | DIR: D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages
  - pywin32-ctypes (0.2.3) | DIR: D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages
  - pyzmq (27.3.0) | DIR: D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages
  - referencing (0.37.0) | DIR: D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages
  - requests (2.34.2) | DIR: D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages
  - requests-oauthlib (2.0.0) | DIR: D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages
  - rich (15.0.0) | DIR: D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages
  - rpds-py (2026.9.1) | DIR: D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages
  - shellingham (1.5.4) | DIR: D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages
  - stack-data (0.6.3) | DIR: D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages
  - tornado (6.6.2) | DIR: D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages
  - traitlets (5.16.1) | DIR: D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages
  - typer (0.29.5) | DIR: D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages | EXE: D:\A130E106_AGY\google-colab-cli\.venv\Scripts\typer.exe
  - typing-inspection (0.4.5) | DIR: D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages
  - typing_extensions (4.16.0) | DIR: D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages
  - tzdata (2026.6) | DIR: D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages
  - urllib3 (2.8.1) | DIR: D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages
  - wcwidth (0.9.6) | DIR: D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages
  - websocket-client (1.9.2) | DIR: D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages | EXE: D:\A130E106_AGY\google-colab-cli\.venv\Scripts\wsdump.exe

=== google-colab-cli 基底 Python 3.12 ===
Python Exe : D:\A130E106_AGY\google-colab-cli\python\cpython-3.12-windows-x86_64-none\python.exe (v3.12.16)
Site-Pkgs  : D:\A130E106_AGY\google-colab-cli\python\cpython-3.12-windows-x86_64-none; D:\A130E106_AGY\google-colab-cli\python\cpython-3.12-windows-x86_64-none\Lib\site-packages
Scripts Dir: D:\A130E106_AGY\google-colab-cli\python\cpython-3.12-windows-x86_64-none\Scripts
Pkg Count  : 1
  - pip (26.3.1) | DIR: D:\A130E106_AGY\google-colab-cli\python\cpython-3.12-windows-x86_64-none\Lib\site-packages

=== Other Python checks ===

Name        Source
----        ------
python.exe  C:\Users\KSU\AppData\Local\Programs\Python\Python310\python.exe
python.exe  C:\Users\KSU\AppData\Local\Microsoft\WindowsApps\python.exe
python3.exe C:\Users\KSU\AppData\Local\Microsoft\WindowsApps\python3.exe
py.exe      C:\Windows\py.exe
```

---

## 步驟 14：列出三個 Python 環境 `Scripts` 目錄內的全部檔案

**指令：**
```powershell
@(
    "C:\Users\KSU\AppData\Local\Programs\Python\Python310\Scripts",
    "D:\A130E106_AGY\google-colab-cli\.venv\Scripts",
    "D:\A130E106_AGY\google-colab-cli\python\cpython-3.12-windows-x86_64-none\Scripts"
) | ForEach-Object {
    Write-Host "=== $_ ==="
    if (Test-Path $_) {
        Get-ChildItem $_ -File | Select-Object -ExpandProperty Name | Sort-Object | ForEach-Object { Write-Host "  $_" }
    } else {
        Write-Host "  (not found)"
    }
}
```

**Exit Code：** `0`

**輸出結果：**
```text
=== C:\Users\KSU\AppData\Local\Programs\Python\Python310\Scripts ===
  pip.exe
  pip3.10.exe
  pip3.exe
=== D:\A130E106_AGY\google-colab-cli\.venv\Scripts ===
  activate
  activate.bat
  activate.csh
  activate.fish
  activate.nu
  activate.ps1
  activate.xsh
  activate_this.py
  cffi-gen-src.exe
  colab.exe
  deactivate.bat
  google-oauthlib-tool.exe
  html2text.exe
  idna.exe
  ipython.exe
  ipython3.exe
  jsonschema.exe
  jupyter.exe
  jupyter-kernel.exe
  jupyter-kernelspec.exe
  jupyter-konsole.exe
  jupyter-migrate.exe
  jupyter-run.exe
  jupyter-troubleshoot.exe
  jupyter-trust.exe
  keyring.exe
  markdown-it.exe
  normalizer.exe
  pydoc.bat
  pygmentize.exe
  python.exe
  pythonw.exe
  typer.exe
  wsdump.exe
=== D:\A130E106_AGY\google-colab-cli\python\cpython-3.12-windows-x86_64-none\Scripts ===
  .empty
```

---

## 本次任務於 `D:\A130E106_AGY` 建立的檔案與目錄

| 路徑 | 說明 |
| --- | --- |
| `D:\A130E106_AGY\google-colab-cli\tools\uv.exe` | 獨立 `uv` 套件管理工具（v0.14.0） |
| `D:\A130E106_AGY\google-colab-cli\python\cpython-3.12-windows-x86_64-none\` | 獨立 Python 3.12.16 基底環境 |
| `D:\A130E106_AGY\google-colab-cli\.venv\` | `google-colab-cli` v0.8.1 獨立虛擬環境（含 68 個套件） |
| `D:\A130E106_AGY\colab.cmd` | 快捷啟動腳本 |
| `D:\A130E106_AGY\python_packages.md` | 本機 Python 環境、套件目錄與執行檔位置清單 |
| `D:\A130E106_AGY\executionA.md` | 本檔：執行過程完整指令與結果紀錄 |
