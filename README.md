# ArchLens

用中文精读 CPU 架构与微架构论文、专利。可以直接粘贴原文分析，也可以指定文件生成带有图表引用的 Markdown 笔记。

## 快速开始

打开支持 Agent Skills 的客户端，在会话中发送：

> 请从 https://github.com/Linger0/ArchLens 安装全部四个技能和配套脚本到当前项目的 `.agents/skills/` 目录，并检查是否安装成功。

安装完成后，粘贴一段论文原文，试着问：

> 请精读这段论文，解释作者如何降低访存延迟，并指出哪些实验数据支持这一结论。

若客户端需要重新加载技能，请在当前项目开启新会话。处理 PDF 时，按下方的 [MinerU 配置说明](#从-pdf-开始) 准备解析工具。

## 选择技能

| 技能 | 使用场景 | 示例指令 |
| --- | --- | --- |
| [paper-read](.agents/skills/paper-read/SKILL.md) | 读论文、对比实验和设计权衡 | `$paper-read` 对比这两篇论文的预取策略，检查基线是否公平。 |
| [patent-read](.agents/skills/patent-read/SKILL.md) | 分析专利方案与权利要求 | `$patent-read` 拆解以下独立权利要求，列出必要技术特征。 |
| [arch-reading-workflow](.agents/skills/arch-reading-workflow/SKILL.md) | 从文件生成笔记并校验插图 | `$arch-reading-workflow` 精读 inputs/paper.md 并保存论文笔记。 |
| [mineru-document-extractor](.agents/skills/mineru-document-extractor/SKILL.md) | 单独解析 PDF、扫描件和 Office 文件 | `$mineru-document-extractor` 把 inputs/report.pdf 转为 Markdown。 |

将示例路径替换为实际文件路径。工作流直接读取 Markdown 和纯文本。论文笔记写入 `outputs/论文/`，专利笔记写入 `outputs/专利/`，解析结果放在 `outputs/mineru/`。笔记用相对路径引用图片，移动笔记时请一并保留图片和目录结构。

## 从 PDF 开始

请先将 `/.mineru/` 和 `/outputs/` 加入项目的 `.gitignore`，避免提交本地凭据和解析产物。

MinerU 会将文档发送至远程服务。准备 Python 3.9 或更高版本、Node.js 和 npm，在项目根目录安装并检查 [MinerU CLI](https://mineru.net/ecosystem?tab=cli)。

    npm install -g mineru-open-api
    python3 -B .agents/skills/mineru-document-extractor/scripts/mineru.py version

10 MB、20 页以内的文档可免 Token 快速提取 Markdown。较大文档或需要提取插图时，先申请 [MinerU Token](https://mineru.net/apiManage/token)，在本机终端运行以下命令并按提示输入。配置保存在当前项目的 `.mineru/config.yaml` 中。

    python3 -B .agents/skills/mineru-document-extractor/scripts/set-token.py

然后在会话中指定文件，例如

> `$arch-reading-workflow` 精读 inputs/patent.pdf，结合附图梳理权利要求并保存专利笔记。

## 可选的 Notion 同步

默认只保存本地笔记。需要同步时，在客户端连接自己的 Notion 账号，授权访问目标数据库，并在精读请求中附上“将完整笔记同步到 Notion”和数据库链接。工作流会先查重，再按数据库字段写入并回读核验。插图上传取决于连接所支持的文件接口。
