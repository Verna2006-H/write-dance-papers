# write-dance-papers · 舞蹈期刊论文写作与审稿

**面向舞蹈人文社会科学研究的中文写作 Skill**

- **豆包、DeepSeek 普通对话**　[下载单文件 TXT](https://github.com/Verna2006-H/write-dance-papers/raw/refs/heads/main/chat/write-dance-papers.txt) · [在线查看与复制](chat/write-dance-papers.txt)
- **DeepSeek Harness（DSH）、Codex、Google Antigravity**　[下载完整 ZIP](https://github.com/Verna2006-H/write-dance-papers/archive/refs/heads/main.zip) · [安装方法](#安装)

## 豆包与 DeepSeek 对话用法

将 TXT 上传到对话中，再发一条消息说明任务。也可以打开文件，复制「通用指令」和所需章节，接着粘贴自己的材料。比如审读提纲时可以这样说。

> 请按附件的通用指令和第 06、07 节审读以下提纲。只指出重复论证和缺少舞例支撑的地方，保留原题，不改写正文。

对话版包含 13 节写作与审稿指南、案例和可复制的提示词。新对话中如看不到附件，请重新上传。文献清单可以在对话中生成，上传 TXT 不会自动连接本机 Zotero 或运行 Excel 脚本。

## 适用范围

你可以带着一个选题、一段舞蹈录像、一份访谈记录或一篇待返修的稿件开始。它会围绕你要解决的问题，协助查找文献、辨析材料、拟定题目与提纲、撰写和修改正文，也可以只审读其中一段。

适用方向包括舞蹈史、舞蹈美学、作品分析与批评、编创研究、舞蹈教育、舞蹈人类学、民族民间舞、非遗与跨文化研究。

[安装](#安装) · [首次设置](SETUP.md) · [可直接复制的提示词](prompts/使用说明与提示词.md) · [舞蹈研究案例](examples/判断与修正.md) · [完整指南](SKILL.md)

## 同一段双人舞，可以怎样写？

在一个[教学示例](examples/判断与修正.md)中，乙在演出时比排练时晚了一拍转身，甲也晚了一拍迈步。排练和演出使用了相同的伴奏。

**写作品分析**，可以从甲迈步前的停顿入手。乙转过身来，甲才迎上前去。短暂的停留让迈步有了回应对方的意味。

**写教学研究**，就要把演出与排练对照起来。排练时，教师曾提示甲等乙转过身再起步。到了演出中，甲虽然晚了一拍迈步，仍与乙的转身相呼应。这就提出了一个教学评价问题。除了看学生是否踩准节拍，教师还可以怎样观察他们对舞伴动作变化的反应？

**如果只有录像**，可以写清两人动作的先后。要写甲有意等待乙，还需要甲本人的讲述等依据。Skill 会把这些区别落实到选材、分节和具体措辞中。

## 从手头的任务开始

| 你正在做什么 | 可以请它这样做 |
| --- | --- |
| [选题与文献检索](references/03-reading.md) | 从我给的论文向前追溯原始记录，再找讨论同一舞段的中外研究。标明哪些读到了全文，哪些只见摘要或转述。 |
| [判断研究贡献](references/04-argument.md) | 找出与我的解释最接近的研究。对照双方使用的舞例，判断我的材料能否补充或修正前人的解释。 |
| [拟题与提纲](references/06-outline.md) | 保留总题，检查这两节是否反复解释同一个现象。给出二级标题，说明每节回答什么问题、用哪些证据。 |
| [舞蹈材料分析](references/07-methods.md) | 对读两场演出录像，标出领舞转身与群舞起势的位置。遇到切镜，说明哪些先后关系还看不清。 |
| [正文与摘要](references/08-writing.md) | 只改这一节。把动作、节奏和队形的变化写具体，说明它们怎样支持我的解释。完成后再核对摘要中的判断。 |
| [引证核验](references/10-sources.md) | 对照访谈记录、田野笔记和现稿，找出把转述写成直接引语、把研究者推断写成受访者原意的地方。 |
| [模拟匿名审稿与返修](references/11-review.md) | 逐条核对外审意见。指出哪些问题需要补证，哪些可以通过调整结构解决。先给意见，不改文件。 |
| [投稿核查](references/12-delivery.md) | 按目标刊的投稿要求检查篇幅、引注、图表和匿名信息，列出仍需核实的项目。 |

全文成稿、合稿或大修后，按**学术审稿、编辑审读、材料复核**三轮复查。先看论点能否经得起其他解释，再读章节衔接与文字，最后回查关键引语、年代、图像和舞例。投稿前请作者核实原始材料，并遵循目标期刊的 AI 使用与披露要求。

## 协作方式和文风可以分开选

- **协作方式**可选导师式提问、学术合作者或高度自主研究。你可以让它一次只追问一个关键问题，也可以划定范围，交给它直接修订。
- **[文风](references/09-style.md)**可沿用个人偏好并参考范文、固定为自己认可的写法，或按目标期刊与当篇范文调整。切换协作方式时可以保留原来的文风。

例如，已有初稿时可以这样提问。

> $write-dance-papers 跳过设置，只用我提供的初稿和访谈记录。按我第一节的文风修改第二节，保留已定标题。如果材料不足以支持某句话，请标出原句和理由，留给我判断。

## 安装

将含有 `SKILL.md` 的整个文件夹放到用户主目录下的 `.agents/skills/write-dance-papers/`。只在一个项目中使用时，可以放到该项目下的同名路径。已有同名 Skill 时，请先备份自己的修改并检查加载位置。

**下载 ZIP**　在仓库顶部选择 **Code → Download ZIP**，解压后将含有 `SKILL.md` 的文件夹改名为 `write-dance-papers`，移到上述位置。检查文件夹是否多套了一层。

**使用 Git**　在 PowerShell、macOS 或 Linux 终端中运行以下命令。

```sh
git clone https://github.com/Verna2006-H/write-dance-papers.git "$HOME/.agents/skills/write-dance-papers"
```

重新打开应用或新建会话。

- [DeepSeek Harness（DSH）](https://github.com/deepseek-ai/deepseek-harness/blob/master/packages/skill/skill-filesystem/README.md) 默认识别上述目录，也可单独放到 `~/.dsh/skills/write-dance-papers/`。只安装一份。新建对话后可说“请使用 write-dance-papers 审读我的舞蹈论文提纲”。
- [Codex](https://developers.openai.com/codex/skills/) 中输入 `$write-dance-papers`，接着写本次任务。
- [Google Antigravity](https://antigravity.google/docs/skills/) 中可以明确说“使用 write-dance-papers 技能”。遇到同名冲突时，检查 `~/.gemini/config/skills/` 中优先加载的副本。

首次使用可以跳过[设置](SETUP.md)，直接用手头的材料。需要检索和归档时，再指定数据库、访问方式、文献库和允许写入的目录。浏览器、视频读取、Word 编辑和数据库访问取决于运行环境及个人权限。

## 文献归档与维护

[检索与归档指南](references/13-literature-management.md)支持按需使用 Zotero 或普通文件夹整理题录和全文。只有使用 [Excel 待获取清单](scripts/pending.py) 时才需要在 Python 3 环境中安装 `openpyxl`（`python -m pip install openpyxl`）。脚本提供清单维护函数，直接运行不会创建文件。修改已有表格前请备份。

通过 Git 安装且没有本地改动时，可在 Skill 目录运行 `git pull --ff-only`。使用 ZIP 或自行改过指南时，请先备份再对照合并。提交反馈时请隐去个人路径、账号与未公开材料。

作者 **Verna2006-H** · [MIT License](LICENSE)
