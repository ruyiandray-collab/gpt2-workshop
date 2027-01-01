[![手写 GPT-2 · 32 步交互课程](docs/cover.svg)](https://ruyiandray-collab.github.io/gpt2-workshop/)

<div align="center">

### [打开在线课程 ↗](https://ruyiandray-collab.github.io/gpt2-workshop/)　 ·　 [下载离线版](https://github.com/ruyiandray-collab/gpt2-workshop/archive/refs/heads/main.zip)

无需登录或安装　·　电脑和手机均可学习　·　进度保存在浏览器

</div>

## 从第一行代码开始

沿着结构图完成 32 步练习，逐步写出分词、注意力、Transformer 模块和文本生成。每一步都可以先读讲解，再写代码、检查结果、答题。完成的模块会在结构图里点亮。

[![学习界面。左侧查看模型结构，中间练习代码，右侧阅读逐步讲解](docs/workshop.png)](https://ruyiandray-collab.github.io/gpt2-workshop/)

| 想做什么 | 从哪里开始 |
| --- | --- |
| 跟着写第一行代码 | 选「跟写」，灰字是提示。按 <kbd>Tab</kbd> 补一个词，按 <kbd>F5</kbd> 检查。 |
| 独立练习 | 切到「填空」或「默写」。进阶模式单独记录进度。 |
| 看一句话怎样变成回答 | 打开「推演」，输入 `hello`，逐步观察分词、注意力和采样。 |
| 读懂 Transformer 论文 | 打开「论文」，对照英文原文、中文译文和讲解，按需放大插图。 |

## 继续学习

**保留进度**　用同一浏览器访问同一网址即可续学。换设备、换浏览器或清理站点数据前，在「学习记录」里导出 JSON，到新环境后导入。进度不会自动跨设备同步。

**离线打开**　解压下载的 ZIP，保留目录结构，直接打开 `index.html`。在线和离线进度可通过导入导出迁移。

**网页版的检查方式**　分词使用内置词表。代码检查会对照当前步骤的参考写法，部分等价写法可能无法通过。网页不执行 Python，也不加载模型权重。模型数值、续写和对话采用教学样例与随机模拟。

---

论文与插图来自 Vaswani 等人的 [Attention Is All You Need](https://arxiv.org/abs/1706.03762v7)。中文译文和讲解供学习参考。编辑器、字体等组件见[第三方许可](./THIRD-PARTY.txt)。
