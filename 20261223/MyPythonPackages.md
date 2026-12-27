# 本機 Python 環境與已安裝套件清單

> 產生日期：2026-12-23
> 未偵測到 Anaconda / Miniconda 或其他標準路徑的 Python 安裝。

---

## 1. 系統 Python 3.10.6（預設 `PATH`）

- **Python 執行檔**：`C:\Users\KSU\AppData\Local\Programs\Python\Python310\python.exe`（另有 `C:\Windows\py.exe` 啟動器）
- **套件目錄（site-packages）**：`C:\Users\KSU\AppData\Local\Programs\Python\Python310\lib\site-packages`
- **執行檔目錄（Scripts）**：`C:\Users\KSU\AppData\Local\Programs\Python\Python310\Scripts`
- **套件總數**：2

| 套件 | 版本 | 安裝目錄 | 執行檔位置 |
| --- | --- | --- | --- |
| `pip` | 22.2.1 | `C:\Users\KSU\AppData\Local\Programs\Python\Python310\lib\site-packages` | `C:\Users\KSU\AppData\Local\Programs\Python\Python310\Scripts\pip.exe`<br>`C:\Users\KSU\AppData\Local\Programs\Python\Python310\Scripts\pip3.exe`<br>`C:\Users\KSU\AppData\Local\Programs\Python\Python310\Scripts\pip3.10.exe` |
| `setuptools` | 63.2.0 | `C:\Users\KSU\AppData\Local\Programs\Python\Python310\lib\site-packages` | （無） |

> 註：`C:\Users\KSU\AppData\Local\Microsoft\WindowsApps\python.exe` 與 `python3.exe` 為 Windows 應用程式商店別名，非獨立安裝環境。

---

## 2. `google-colab-cli` 基底 Python 3.12.16（由 `uv` 下載）

- **Python 執行檔**：`D:\A130E106_AGY\google-colab-cli\python\cpython-3.12-windows-x86_64-none\python.exe`
- **套件目錄（site-packages）**：`D:\A130E106_AGY\google-colab-cli\python\cpython-3.12-windows-x86_64-none\Lib\site-packages`
- **執行檔目錄（Scripts）**：`D:\A130E106_AGY\google-colab-cli\python\cpython-3.12-windows-x86_64-none\Scripts`（空）
- **套件總數**：1

| 套件 | 版本 | 安裝目錄 | 執行檔位置 |
| --- | --- | --- | --- |
| `pip` | 26.3.1 | `D:\A130E106_AGY\google-colab-cli\python\cpython-3.12-windows-x86_64-none\Lib\site-packages` | （無） |

---

## 3. `google-colab-cli` 獨立虛擬環境（Python 3.12.16）

- **Python 執行檔**：
  - `D:\A130E106_AGY\google-colab-cli\.venv\Scripts\python.exe`
  - `D:\A130E106_AGY\google-colab-cli\.venv\Scripts\pythonw.exe`
- **套件目錄（site-packages）**：`D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages`
- **執行檔目錄（Scripts）**：`D:\A130E106_AGY\google-colab-cli\.venv\Scripts`
- **快捷啟動腳本**：`D:\A130E106_AGY\colab.cmd`
- **獨立 `uv` 工具**：`D:\A130E106_AGY\google-colab-cli\tools\uv.exe`（v0.14.0）
- **套件總數**：68（17 個含執行檔，51 個純函式庫）

### 3.1 含有執行檔的套件（17 個）

| 套件 | 版本 | 安裝目錄 | 執行檔位置 |
| --- | --- | --- | --- |
| `cffi` | 2.1.1 | `D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages` | `D:\A130E106_AGY\google-colab-cli\.venv\Scripts\cffi-gen-src.exe` |
| `charset-normalizer` | 3.5.3 | `D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages` | `D:\A130E106_AGY\google-colab-cli\.venv\Scripts\normalizer.exe` |
| `google-auth-oauthlib` | 1.6.0 | `D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages` | `D:\A130E106_AGY\google-colab-cli\.venv\Scripts\google-oauthlib-tool.exe` |
| `google-colab-cli` | 0.8.1 | `D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages` | `D:\A130E106_AGY\google-colab-cli\.venv\Scripts\colab.exe` |
| `html2text` | 2025.4.15 | `D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages` | `D:\A130E106_AGY\google-colab-cli\.venv\Scripts\html2text.exe` |
| `idna` | 3.22 | `D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages` | `D:\A130E106_AGY\google-colab-cli\.venv\Scripts\idna.exe` |
| `ipython` | 9.19.1 | `D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages` | `D:\A130E106_AGY\google-colab-cli\.venv\Scripts\ipython.exe`<br>`D:\A130E106_AGY\google-colab-cli\.venv\Scripts\ipython3.exe` |
| `jsonschema` | 4.26.0 | `D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages` | `D:\A130E106_AGY\google-colab-cli\.venv\Scripts\jsonschema.exe` |
| `jupyter_client` | 8.10.0 | `D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages` | `D:\A130E106_AGY\google-colab-cli\.venv\Scripts\jupyter-kernel.exe`<br>`D:\A130E106_AGY\google-colab-cli\.venv\Scripts\jupyter-kernelspec.exe`<br>`D:\A130E106_AGY\google-colab-cli\.venv\Scripts\jupyter-run.exe` |
| `jupyter_core` | 5.9.1 | `D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages` | `D:\A130E106_AGY\google-colab-cli\.venv\Scripts\jupyter.exe`<br>`D:\A130E106_AGY\google-colab-cli\.venv\Scripts\jupyter-migrate.exe`<br>`D:\A130E106_AGY\google-colab-cli\.venv\Scripts\jupyter-troubleshoot.exe` |
| `jupyter_kernel_client` | 0.9.0 | `D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages` | `D:\A130E106_AGY\google-colab-cli\.venv\Scripts\jupyter-konsole.exe` |
| `keyring` | 25.7.0 | `D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages` | `D:\A130E106_AGY\google-colab-cli\.venv\Scripts\keyring.exe` |
| `markdown-it-py` | 4.4.0 | `D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages` | `D:\A130E106_AGY\google-colab-cli\.venv\Scripts\markdown-it.exe` |
| `nbformat` | 5.11.1 | `D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages` | `D:\A130E106_AGY\google-colab-cli\.venv\Scripts\jupyter-trust.exe` |
| `Pygments` | 2.21.1 | `D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages` | `D:\A130E106_AGY\google-colab-cli\.venv\Scripts\pygmentize.exe` |
| `typer` | 0.29.5 | `D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages` | `D:\A130E106_AGY\google-colab-cli\.venv\Scripts\typer.exe` |
| `websocket-client` | 1.9.2 | `D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages` | `D:\A130E106_AGY\google-colab-cli\.venv\Scripts\wsdump.exe` |

### 3.2 其餘相依函式庫套件（51 個，無獨立 `.exe`）

| 套件 | 版本 | 安裝目錄 |
| --- | --- | --- |
| `annotated-doc` | 0.0.7 | `D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages` |
| `annotated-types` | 0.8.0 | `D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages` |
| `asttokens` | 3.0.2 | `D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages` |
| `attrs` | 26.1.0 | `D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages` |
| `certifi` | 2026.11.20 | `D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages` |
| `click` | 8.5.1 | `D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages` |
| `colorama` | 0.4.6 | `D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages` |
| `cryptography` | 51.0.1 | `D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages` |
| `executing` | 2.3.0 | `D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages` |
| `fastjsonschema` | 2.22.3 | `D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages` |
| `filelock` | 4.7.0 | `D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages` |
| `google-auth` | 2.63.7 | `D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages` |
| `ipython_pygments_lexers` | 1.2.0 | `D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages` |
| `jaraco.classes` | 3.4.0 | `D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages` |
| `jaraco.context` | 6.1.2 | `D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages` |
| `jaraco.functools` | 4.6.0 | `D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages` |
| `jedi` | 0.20.2 | `D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages` |
| `jsonschema-specifications` | 2025.9.1 | `D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages` |
| `jupyter-mimetypes` | 0.3.0 | `D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages` |
| `matplotlib-inline` | 0.2.2 | `D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages` |
| `mdurl` | 0.1.2 | `D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages` |
| `more-itertools` | 11.2.1 | `D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages` |
| `oauthlib` | 4.0.1 | `D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages` |
| `packaging` | 26.4 | `D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages` |
| `parso` | 0.8.8 | `D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages` |
| `platformdirs` | 4.16.0 | `D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages` |
| `prompt_toolkit` | 3.0.53 | `D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages` |
| `psutil` | 7.2.2 | `D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages` |
| `pure_eval` | 0.2.4 | `D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages` |
| `pyasn1` | 0.6.5 | `D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages` |
| `pyasn1_modules` | 0.4.2 | `D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages` |
| `pycparser` | 3.12 | `D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages` |
| `pydantic` | 2.14.4 | `D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages` |
| `pydantic_core` | 2.50.5 | `D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages` |
| `python-dateutil` | 4.0.0 | `D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages` |
| `pywin32-ctypes` | 0.2.3 | `D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages` |
| `pyzmq` | 27.3.0 | `D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages` |
| `referencing` | 0.37.0 | `D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages` |
| `requests` | 2.34.2 | `D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages` |
| `requests-oauthlib` | 2.0.0 | `D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages` |
| `rich` | 15.0.0 | `D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages` |
| `rpds-py` | 2026.9.1 | `D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages` |
| `shellingham` | 1.5.4 | `D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages` |
| `stack-data` | 0.6.3 | `D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages` |
| `tornado` | 6.6.2 | `D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages` |
| `traitlets` | 5.16.1 | `D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages` |
| `typing-inspection` | 0.4.5 | `D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages` |
| `typing_extensions` | 4.16.0 | `D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages` |
| `tzdata` | 2026.6 | `D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages` |
| `urllib3` | 2.8.1 | `D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages` |
| `wcwidth` | 0.9.6 | `D:\A130E106_AGY\google-colab-cli\.venv\Lib\site-packages` |
