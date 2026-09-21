# ArchLens

ArchLens 是一个专注 CPU 微架构领域的论文与专利精读项目。

## 准备工作

### 安装 MinerU

本项目依赖 MinerU 文档提取技能。如果当前环境没有该技能，请先按照官方文档安装对应的 [Skill](https://mineru.net/ecosystem) 和 [CLI](https://mineru.net/ecosystem?tab=cli)。

在对话窗口输入以下指令安装 Skill：

```
帮我安装这个 Skill：https://github.com/opendatalab/MinerU-Ecosystem/blob/main/skills/SKILL.md
```

在终端输入以下命令安装 `mineru-open-api` CLI：

```bash
npm install -g mineru-open-api
```

验证安装：

```bash
mineru-open-api version
```

### 配置 MinerU API

没有 API 也能使用 MinerU，不过只能提取文字内容，配置 API 后可以提取图片。需要先在 [API Token 管理页面](https://mineru.net/apiManage/token) 申请 Token，然后通过定义环境变量或用命令行进行授权。

方案一、定义环境变量 `MINERU_TOKEN`：

```bash
export MINERU_TOKEN="your-mineru-token"
```

方案二、用命令行授权：

```bash
mineru-open-api auth
```

验证 Token 是否有效：

```bash
mineru-open-api auth --verify
```

## 如何使用

用 Claude Code 或 Codex 接入该项目，把论文和专利分别保存在 `source-paper` 和 `source-patent` 目录下，在对话窗口输入指令，例如：

```
总结论文 Sridhar et al. - 2020 - Load Driven Branch Predictor (LDBP)
```

Agent 会进行文档提取并精读，在目录 `reading-notes` 输出阅读笔记。

## Checklist

- [ ] 根据阅读笔记生成 Presentation

