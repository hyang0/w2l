# Win2Linux Path Converter (w2l)

一个简单的命令行工具，用于在 Windows 路径格式和 Linux (Git Bash/WSL) 路径格式之间进行转换。

## 功能特点

*   **双向转换**：
    *   Windows -> Linux (默认): `C:\Windows` -> `/c/Windows`
    *   Linux -> Windows: `/c/Windows` -> `c:\Windows`
*   **智能识别**：能够识别字符串中的路径并进行转换，保留上下文结构（如 `export PATH='...'`）。
*   **灵活输入**：支持命令行参数输入和标准输入（管道）。

## 使用方法

### 1. Windows 转 Linux (默认)

将 Windows 路径转换为 Git Bash / WSL 风格的挂载路径。

**参数模式：**
```bash
python w2l.py "C:\Program Files\Git\bin"
# 输出: /c/Program Files/Git/bin
```

**管道模式：**
```bash
echo "C:\Windows" | python w2l.py
# 输出: /c/Windows
```

**复杂字符串：**
```bash
python w2l.py "export PATH='C:\Windows;D:\Tools'"
# 输出: export PATH='/c/Windows;/d/Tools'
```

### 2. Linux 转 Windows

使用 `-w` 或 `--to-win` 参数将 Linux 挂载路径转回 Windows 路径。

**参数模式：**
```bash
python w2l.py -w "/c/Program Files/Git/bin"
# 输出: c:\Program Files\Git\bin
```

**管道模式：**
```bash
echo "/d/projects/code" | python w2l.py -w
# 输出: d:\projects\code
```

## 命令行参数

```text
usage: w2l.py [-h] [-w] [-l] [text [text ...]]

Convert paths between Windows and Linux formats.

positional arguments:
  text            The text containing paths to convert.

optional arguments:
  -h, --help      show this help message and exit
  -w, --to-win    Convert Linux paths to Windows paths.
  -l, --to-linux  Convert Windows paths to Linux paths (default).
```

## 要求

*   Python 3.x
*   无需额外依赖库
