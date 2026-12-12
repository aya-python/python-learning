# Python 学习记录

从 2026-11-24 开始学 Python，零基础转行，目标方向：AI 应用开发。

这里是学习过程中的练习代码和三个小工具。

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

从零重写的版本，只输出字符数和词频 Top 5，结果写入 `最终结果.txt`。

```powershell
py wenben_v2.py sample.txt
```

### `pingfen.py` — 成绩统计

给定一串分数，算出及格人数、不及格人数、最高分，写入 `成绩单.txt`。

```powershell
py pingfen.py
```

## 目录说明

| 文件 | 内容 |
|---|---|
| `wenben.py` | 文本统计工具（完整版） |
| `wenben_v2.py` | 文本统计工具（精简版，从零重写） |
| `pingfen.py` | 成绩统计练习（函数 + 打擂台 + 写文件） |
| `sample.txt` / `text.txt` | 测试用文本 |
| `最终结果.txt` / `成绩单.txt` | 工具的输出 |
| `wordcount.py` | 早期词频练习 |
| `mytool.py` / `tools.py` | 练习用的小模块 |
| 其他 `.py` 文件 | 语法练习 |

## 学习进度

- [x] Python 基础语法（变量、字符串、列表、字典、函数、文件读写、异常处理）
- [x] git 基本操作（init / add / commit / push）
- [x] 不看教程写出 20–30 行的工具
- [ ] 虚拟环境 + 第三方库（requests、JSON）
- [ ] 调用大模型 API

## 运行环境

- Python 3.15.2
- VS Code
- Windows

## 联系

GitHub: [@aya-python](https://github.com/aya-python)
