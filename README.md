# Poem

一个面向中文古诗学习的旧版文档生成项目。项目使用 Python 2 读取古诗、词汇和新华字典数据，为诗文中的生字添加拼音、释义、部首、词汇提示和索引，再通过 XeLaTeX 生成适合阅读与学习的 PDF 诗集。

> 这是一个历史归档项目。仓库保留了 2015–2018 年间的源码、数据和已生成文档；当前代码未经 Python 3 或现代 TeX 发行版迁移。

## 主要功能

- 按题目、朝代、作者和正文解析古诗文本。
- 使用新华字典数据补充拼音、释义、部首和字频信息。
- 标记生字，汇总每首诗涉及的生字与相关词汇。
- 生成目录、作者索引和生字索引。
- 通过 XeLaTeX 输出带中文字体、拼音和田字格的双面 PDF。
- 从已学习汉字中随机生成拼音/组词练习题。

## 项目结构

| 路径 | 说明 |
| --- | --- |
| `genpoemv3.py` | 功能最完整的主生成器，也是 2018 年最终文档所对应的版本。 |
| `gushiv2.txt` | 主生成器读取的古诗源数据。 |
| `xinhuadicts/` | 新华字典抓取、更新脚本及序列化字典数据。 |
| `frevocabulary.txt` | 常用词汇数据。 |
| `bushouname.txt` | 部首名称与读音数据。 |
| `delwordexp.txt` | 字典释义裁剪规则。 |
| `GenQuiz.py` | 从 `wordstudied.uni` 随机生成练习题。 |
| `v1/`, `v2/` | 早期生成器和历史输出。 |
| `newPoemGen/` | 2016 年开始的面向对象重构草稿；代码和数据尚不完整，不能直接运行。 |
| `v2_201810071256.tex/.pdf` | 现存最新的一次完整构建产物。 |

## 历史构建环境

代码语法和 API 表明它面向 Python 2，且生成流程使用 Unix 风格的 `mv`/`rm` 命令。所需工具大致包括：

- Python 2.x
- XeLaTeX
- `zhmakeindex`
- CJK 字体 `KaiTi`
- LaTeX 宏包：`xeCJK`、`multind`、`xpinyin`、`hyperref`、`multitoc`、`footmisc`、`fancyhdr`、`tikz` 等

当前机器只检测到 Python 3.11，未检测到 `xelatex` 或 `zhmakeindex`，因此没有重新执行旧构建。直接用 Python 3 运行会遇到 `print` 语法、`decode()` 调用等兼容性问题。

## 原始生成流程

在兼容的 Python 2 与 TeX 环境中，从仓库根目录运行：

```sh
python2 genpoemv3.py
```

主脚本会：

1. 读取古诗、词汇、部首和字典数据；
2. 写出临时 `temp.tex`；
3. 依次运行 `xelatex`、两次 `zhmakeindex` 和第二次 `xelatex`；
4. 将成功产物保存为 `v2_YYYYMMDDHHMM.tex` 和 `v2_YYYYMMDDHHMM.pdf`；
5. 写出 `wordstudied.uni`，并清理辅助文件。

生成练习题的历史命令为：

```sh
python2 GenQuiz.py
```

注意：这些脚本会覆盖或删除工作目录中的临时文件。建议先在隔离环境中迁移和验证，再运行。

## 已归档版本

- `v1/poem201605071309.*`：2016-05-07 的 v1 输出。
- `v2_201611131553.*`：2016-11-13 的 v2 输出。
- `v2_201810071256.*`：2018-10-07 的最新完整输出。
- `Poem.tex/.pdf`：未带版本时间戳的一份历史副本。

首次 Git 提交时间采用 `v2_201810071256.pdf` 的文件完成时间：**2018-10-07 13:56:15（America/New_York，当时为 UTC-04:00）**。

## 维护建议

若要恢复开发，建议先把数据文件从 `eval()` 载入方式迁移到 JSON，再将脚本升级到 Python 3，并用 `pathlib`/`subprocess` 替换平台相关的 shell 命令。之后再针对现代 TeX Live 或 MiKTeX 固定可复现的依赖版本。

## 许可证

仓库中的原创脚本采用 MIT 许可证，见 `LICENSE`。`xinhuadicts/` 中的字典数据抓取自第三方网站（hanzizidian.com），古诗原文属于公共领域，二者均不在 MIT 许可范围内；字典数据的使用和再分发请遵守原网站的条款。
