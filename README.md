[![手写 GPT-2 · 32 步交互课程](docs/cover.svg)](https://ruyiandray-collab.github.io/gpt2-workshop/)

<div align="center">

[![下载 Windows 本地版（.exe）](docs/download-windows.svg)](https://github.com/ruyiandray-collab/gpt2-workshop/releases/latest/download/GPT2-Workshop-Setup.exe)

**强烈建议使用本地版，把自己写的代码在本地跑起来，亲眼看看运行结果。**

[打开在线课程 ↗](https://ruyiandray-collab.github.io/gpt2-workshop/)　 ·　 [下载离线网页版](https://github.com/ruyiandray-collab/gpt2-workshop/archive/refs/heads/main.zip)

[新手教程](#新手教程)　·　[学习路线](#4-32-步学习路线)　·　[保存进度](#5-保存进度和代码)

</div>

## 新手教程

第一次打开，可以先让屏幕显示 `我要手写 GPT-2`，答完第一题，再进入第 2 步。

### 1. 打开课程

- **Windows 推荐用本地版。** 点击[下载 Windows 本地版](https://github.com/ruyiandray-collab/gpt2-workshop/releases/latest/download/GPT2-Workshop-Setup.exe)，运行 `GPT2-Workshop-Setup.exe`（约 280 MiB）。安装后从桌面或开始菜单打开「手写 GPT-2」。不用另装 Python、PyTorch 或下载模型。安装包尚未签名，下载来源和 SHA-256 校验值见[发布说明](https://github.com/ruyiandray-collab/gpt2-workshop/releases/tag/v1.3.0)。
- **Mac、Linux、平板和手机**　直接[打开在线课程](https://ruyiandray-collab.github.io/gpt2-workshop/)。网页版按参考写法核对代码，模型结果为模拟示例。手机上用顶部的「结构图」「代码」「讲解与答题」切换面板。想完整跟写，建议用带键盘的电脑。

电脑上先读右侧讲解，在中间写代码，左侧结构图会随进度点亮。忘了下一步做什么，就看代码框下方的向导。

### 2. 写下第一行代码

1. 保持「跟写」模式，读完第 1 步「写下第一行代码」的讲解，点「看懂了 开始写」。
2. 点击代码框第 1 行，照着灰字输入下面这行代码。括号和双引号要用英文半角符号。

   ```python
   print("我要手写 GPT-2")
   ```

   **灰字只是提示，还没有写进代码。** 可以自己打字，也可以按 <kbd>Tab</kbd> 逐段补全，直到这一行没有剩余的灰字。

3. 点「运行检查」或按 <kbd>F5</kbd>。在「运行结果」里，你应该能看到下面这句话。

   ```text
   我要手写 GPT-2
   ```

4. 进入「答题」，选出答案。答对后，点底部的「下一步」进入「借来工具箱」。

想试试代码到底改变了什么？在 Windows 本地版把引号里的文字换成自己的名字，再点「运行检查」。看一眼输出，试着解释为什么屏幕上没有显示引号。

### 3. 导入工具

保留第 1 步的代码，在「借来工具箱」下方依次输入这四行。每写完一行按 <kbd>Enter</kbd> 换行。

```python
import math
import torch
import regex
from gpt2_files import load_vocab, load_weights
```

再次点「运行检查」。这几行只负责导入工具，本身不会打印新内容。本地版会从头运行已写的代码，所以你还会看到第 1 步输出的文字。看到检查通过，就可以继续答题了。

<details>
<summary><strong>卡住了？点这里排查</strong></summary>

| 看到的情况 | 怎么处理 |
| --- | --- |
| 本地版提示没有找到 `torch`，或网页版提示第 4 行还没写 | 看看 `import torch` 是否仍是灰字。点击这一行开头，输入整行，或在跟写模式下按两次 <kbd>Tab</kbd>，再检查。下一行的 `import regex` 要保留。 |
| 第 1 步报错 | 检查 `print` 是否全小写、括号和引号是否成对，行首不要加空格。 |
| 按 <kbd>F5</kbd> 没有运行 | 直接点「运行检查」。部分键盘需要配合 <kbd>Fn</kbd> 使用功能键。 |
| 看不懂某一行 | 打开「行间讲解」，点代码段标题旁的「讲解」。想从头练当前步骤，可以点「重写」。 |
| 想看参考代码 | 「看答案」会把当前步骤填成参考代码。想留下自己的写法，先复制一份。 |

</details>

### 4. 32 步学习路线

建议先跟写一遍，再用「填空」或「默写」复习。

| 步骤 | 这一段要弄懂什么 |
| --- | --- |
| 1–3 | 如何运行代码、导入工具、设置模型参数？ |
| 4–8 | 一句话怎样变成编号，再还原成文字？ |
| 9–13 | 怎样把分数变成概率，怎样变换和归一化向量？ |
| 14–20 | 注意力如何分配权重？为什么不能偷看后面的词？ |
| 21–23 | 怎样把注意力和前馈网络组装成一个 Transformer 模块？ |
| 24–28 | 怎样把模块叠成 GPT，给下一个词的候选打分？ |
| 29–32 | 怎样加载权重、抽取下一个词，最后让模型续写和对话？ |

[![第 18 步的学习界面。左侧是模型结构，中间是代码，右侧是因果掩码实验](docs/workshop.png)](https://ruyiandray-collab.github.io/gpt2-workshop/)

### 5. 保存进度和代码

- **Windows 本地版**自动保存学习进度。想保留自己写的程序，点击「导出代码」。课程模式下会导出已通过步骤的代码。
- **网页版**在当前浏览器保存进度和草稿。换设备或清理站点数据前，打开「学习记录」→「导出记录」，保存 JSON 文件。在新浏览器中使用「导入记录」恢复。导入会替换当前网页的记录。
- **离线网页版**解压下载的 ZIP，保持目录结构，双击 `index.html`。在线和离线网页之间也可以用 JSON 迁移进度。Windows 本地版与网页版的进度分开保存。

注意区分两种文件。`.py` 保存代码，`.json` 保存网页版学习进度和草稿。

## 还有哪些功能

| 想做什么 | 从哪里开始 |
| --- | --- |
| 看一句话怎样变成回答 | 打开「推演」，输入 `hello`，逐步观察分词、注意力和采样。 |
| 读懂 Transformer 论文 | 打开「论文」，对照英文原文、中文译文和讲解，按需放大插图。 |
| 复习概念 | 点讲解中高亮的名词，再到「知识册」回看。 |
| 独立练习 | 「进阶」模式单独记录进度。「硬核」模式下，本地版可以创建练习项目，网页版可下载任务书。 |

**网页版的检查方式**　分词使用内置词表。代码检查会对照当前步骤的参考写法，部分等价写法可能无法通过。网页不执行 Python，也不加载模型权重。模型数值、续写和对话采用教学样例与随机模拟。

---

论文与插图来自 Vaswani 等人的 [Attention Is All You Need](https://arxiv.org/abs/1706.03762v7)。中文译文和讲解供学习参考。编辑器、字体等组件见[第三方许可](./THIRD-PARTY.txt)。
