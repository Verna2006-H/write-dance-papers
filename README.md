# write-dance-papers · 舞蹈期刊论文写作与审稿

**持续更新中 · 中文 · Codex / Google Antigravity · MIT**

我在写舞蹈论文时，常遇到这样的难题：找到了几篇讨论同一舞段的文章，它们说的是同一个演出版本吗？一份访谈能把我的判断支持到哪一步？这套 Skill 把这些追问放进选题、查文献、拟提纲和审稿的过程。

目前我自己用下来，**舞蹈类文献收集、拟题和提纲**已经小有成效，用起来比较顺手。**正文写作还没有完全调好**，尤其需要作者亲自判断论点、核对出处、推敲语言。我会继续更新。用词、结构和审美里难免有我的个人倾向，欢迎按你的口味、要求和工作习惯自由修改。

## 安装后的第一件事

先看 [首次设置卡](SETUP.md)。换成自己的浏览器、数据库、学校访问方式、文献管理软件与目录。可以全部跳过，只用手头材料。作者的校园入口和个人资料库不随项目发布。无需购买特定软件。

## 安装

两端本地环境可共用一份。已安装同名技能时先备份并检查加载位置，避免覆盖自定义内容。请先审阅文件和可选脚本。

**下载 ZIP**：GitHub 顶部选择 Code → Download ZIP，解压后将含 SKILL.md 的文件夹改名为 write-dance-papers。把整个文件夹放入用户主目录的 .agents/skills/ 下（没有就创建）。不要多套一层目录。

**使用 Git**：也可在终端运行下面一条命令，已有同名目录时不要重复克隆。

Windows PowerShell
```powershell
git clone https://github.com/Verna2006-H/write-dance-papers.git "$HOME/.agents/skills/write-dance-papers"
```

macOS / Linux
```sh
git clone https://github.com/Verna2006-H/write-dance-papers.git "$HOME/.agents/skills/write-dance-papers"
```

确认文件为 `~/.agents/skills/write-dance-papers/SKILL.md`。只给单个项目使用时可放到项目下的 `.agents/skills/write-dance-papers/`。重新打开应用或新会话。

- [Codex](https://developers.openai.com/codex/skills/)：输入 `$write-dance-papers` 并接上任务。
- [Google Antigravity](https://antigravity.google/docs/skills/)：在对话里明确要求“使用 write-dance-papers 技能”。若遇同名冲突，检查 `~/.gemini/config/skills/` 中优先加载的副本。
- 验证：请它“使用 write-dance-papers，跳过设置，只按拟题指南审查《舞剧的艺术价值》，先指出题目过大的原因，不写正文”。检查实际加载的 Skill 及拟题指南。浏览器、文献库、Word 和网络能力由各自环境提供，本地安装不会自动同步到云端。

## 按阶段使用

| 任务 | 可直接说 |
| --- | --- |
| 文献 | 从我给的论文追溯有关这段独舞的早期记录，区分全文、摘要和二手转述。 |
| 选题 | 通过导师式提问，一次问一个问题，帮我把选题缩到现有材料能够支撑的范围。 |
| 提纲 | 保留题目，给到二级标题，注明每一节用什么证据解决什么问题，合并交叉内容。 |
| 审稿 | 对照最接近的前人成果，指出我的观点推进了哪一步。只审稿，不改文件。 |

[18 条提示词](prompts/使用说明与提示词.md) · [工作流程与全部模块](SKILL.md) · [判断案例](examples/判断与修正.md)

可独立切换导师式、学术合作者、高度自主研究，以及个人偏好加范文、固定个人文风、目标期刊适配。修改文风可从 [文风指南](references/09-style.md) 入手。请遵循投稿期刊的 AI 使用及披露要求，逐项核实引文和证据。

## 可选功能与更新

普通写作使用 Markdown 指南。仅在选用 [Excel 缺件清单](references/13-literature-management.md) 时，需在自己的 Python 3 环境安装 openpyxl（`python -m pip install openpyxl`）。[清单脚本](scripts/pending.py) 提供函数，直接运行不会创建文件。修改已有表格前请备份。

Git 安装且无本地改动时，在技能目录运行 `git pull --ff-only`。自行调教过的版本建议先备份或 Fork 后再对照合并。ZIP 用户重新下载并比较修改。提交反馈时请隐去个人路径、账号与未公开材料。

作者 **Verna2006-H** · [MIT License](LICENSE)
