# Python 学习记录

从 2026-11-24 开始学 Python，零基础转行，目标方向：AI 应用开发。

这里是学习过程中的练习代码和几个小工具。

## 环境

用的是虚拟环境（`.venv`），依赖写在 `requirements.txt` 里。

```powershell
# 第一次用：建环境、激活
py -m venv .venv
.venv\Scripts\Activate.ps1

# 装依赖
pip install -r requirements.txt
```

## 工具

### `wenben.py` — 文本统计（完整版）

读取一个 txt 文件，统计总行数、字符数、单词数，并算出词频 Top 5。

- 支持用命令行传文件名，不传时默认用 `sample.txt`
- 文件不存在时给出提示，不会崩
- 还可以额外指定一个词，统计它出现的次数
- 结果写入 `最终结果.txt`

```powershell
py wenben.py sample.txt
py wenben.py sample.txt python
```

### `wenben_v2.py` — 文本统计（精简版）

从零重写的版本，只输出字符数和词频 Top 5，结果写入 `最终结果.txt`，
另外把词频全部存进 `词频.json`（文件内容坏了会提示，不会崩）。

```powershell
py wenben_v2.py sample.txt
```

### `pingfen.py` — 成绩统计

给定一串分数，算出及格人数、不及格人数、最高分，写入 `成绩单.txt`。

```powershell
py pingfen.py
```

### `tianqi.py` — 查天气

调公开天气接口，打印城市 / 温度 / 天气，并把三项存进 `天气.json`。

- 带超时，网络出问题时提示“网络出问题了”并退出，不崩

```powershell
py tianqi.py
```

## 目录说明

| 文件 | 内容 |
|---|---|
| `wenben.py` | 文本统计工具（完整版） |
| `wenben_v2.py` | 文本统计工具（精简版，从零重写） |
| `pingfen.py` | 成绩统计练习 |
| `tianqi.py` | 调天气接口的小工具 |
| `wenben_lib.py` | 洗词函数（被 wenben_v2 引用） |
| `sample.txt` / `text.txt` | 测试用文本 |
| `最终结果.txt` / `成绩单.txt` / `天气.json` / `词频.json` | 工具的输出 |
| `requirements.txt` | 依赖清单 |
| `wordcount.py` | 早期词频练习 |
| `mytool.py` / `tools.py` | 练习用的小模块 |
| 其他 `.py` / `.html` / `.txt` | 语法练习 |

## 学习进度

- [x] Python 基础语法（变量、字符串、列表、字典、函数、文件读写、异常处理）
- [x] git 基本操作（status / add / commit / push / diff / branch / merge）
- [x] 不看教程写出 20–30 行的工具
- [x] 虚拟环境 + 依赖清单
- [x] JSON 读写
- [x] 调公开接口（requests）
- [ ] 调大模型 API

## 运行环境

- Python 3.15.2
- VS Code
- Windows

## 联系

GitHub: [@aya-python](https://github.com/aya-python)
