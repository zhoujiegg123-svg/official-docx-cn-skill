# official-docx-cn-skill

面向 AI 助手的中文公文格式排版技能。

这个技能用于把 Markdown 或 Word 文档整理成规范、正式、适合打印的中文正式公文风格 `.docx`。它适合述职述廉、汇报材料、讲话稿、总结报告、正式说明材料等场景，重点解决标题层级、字体、行距、页边距和页码样式的一致性问题。

## 适用场景

- 把 Markdown 转成正式公文风格 Word
- 把现有 Word 文档重新整理成规范版式
- 处理述职述廉、汇报材料、讲话稿、总结报告
- 统一标题层级、正文样式、固定行距和页码格式
- 对不规范的 Word 文档按段落内容重新识别结构并重建版式

## 主要能力

- 支持 Markdown 和 DOCX 两类输入
- 统一 A4 纸张、页边距、固定 `28 pt` 行距
- 区分主标题、署名日期、二级标题、三级题头和正文
- 对样式混乱的 DOCX 采用“重建结构”而不是“硬修样式”
- 使用奇偶页不同页脚，页码样式为 `— 1 —`
- 优先通过脚本稳定生成，减少一次性手工调整

## 设计原则

- 一致性优先于临时修补
- 当原文样式不可靠时，优先重建结构
- 明确区分标题、署名、正文和题头角色
- 尽量通过脚本修正问题，而不是手工一点点改样式

## 安装方式

将 `official-docx-cn` 文件夹放入你的 agent skill 目录中，然后按你的运行环境要求重载或重启。

如果你的环境支持 `agents/openai.yaml` 这类 skill 元数据文件，请与 `SKILL.md` 一起保留。

## 依赖

脚本依赖：

- Python 3
- `python-docx`

示例安装：

```bash
pip install python-docx
```

## 仓库结构

```text
official-docx-cn-skill/
├─ README.md
├─ LICENSE
├─ .gitignore
├─ official-docx-cn/
│  ├─ SKILL.md
│  ├─ scripts/
│  │  └─ build_official_doc.py
│  ├─ agents/
│  │  └─ openai.yaml
│  └─ references/
│     └─ format-rules.md
└─ examples/
   └─ screenshots/
```

## 常见触发语

- 公文格式
- 按公文格式排版
- 转成正式 Word
- 把这个材料整理成正式版式
- 生成正式中文 DOCX

## 字体与授权说明

本技能默认推荐使用以下字体：

- `方正小标宋_GBK`
- `方正黑体_GBK`
- `方正楷体_GBK`
- `方正仿宋_GBK`
- `Times New Roman`

说明：

- 本仓库不包含任何商业字体文件。
- 如需使用方正字体，请由实际使用者自行合法获取并确认授权范围。
- 如果本机没有安装推荐字体，Word 可能自动回退到本地字体，最终版式可能略有差异。
- 使用本技能生成的文档或打印件，其字体合规性由实际使用者自行确认。

参考：

- [方正字库商业模式说明](https://www.foundertype.com/index.php/About/aboutUsBus.html)
- [方正字库授权说明](https://www.foundertype.com/index.php/About/powerAllowPro.html)

## 仓库内容

- `official-docx-cn/SKILL.md`：技能入口与工作流说明
- `official-docx-cn/scripts/build_official_doc.py`：核心生成脚本
- `official-docx-cn/references/format-rules.md`：格式规则与分类规则
- `official-docx-cn/agents/openai.yaml`：支持界面的元数据
- `examples/`：用于放脱敏示例文件和截图

## 发布前自查

- 确认没有放入私有文档
- 确认示例文件已经脱敏
- 不要上传字体文件，除非你明确拥有再分发权限
- 如果你改写了格式规则，建议写成“项目采用的版式约定”，不要写成某官方模板原样发布
