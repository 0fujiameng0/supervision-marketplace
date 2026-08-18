# supervision-marketplace

我的 CodeBuddy 插件自建市场（marketplace）仓库。

## 插件列表

| 插件名 | 说明 | 版本 |
|---|---|---|
| supervision-plan-review | 监理施工方案深度条款比对审核技能：覆盖施工组织设计、专项施工方案、危大工程安全专项方案、安全应急预案四类，逐条比对现行规范条文并输出 Word 审核意见书 | 1.0.0 |

## 目录结构

```
supervision-marketplace/
├── marketplace.json                              # 市场清单（被 CodeBuddy 市场解析）
└── plugins/
    └── supervision-plan-review/                  # 插件包
        ├── .codebuddy-plugin/plugin.json         # 插件清单
        └── skills/supervision-plan-review/        # 技能本体（SKILL.md / scripts / references）
```

## 在 CodeBuddy 中添加本市场

将本仓库的 git 地址（或打包后的 zip 公开下载地址）填入 CodeBuddy「设置 → 插件 / 市场 → 添加市场」，
添加后 `supervision-plan-review` 即出现在市场列表，可一键安装。

## 发布说明

- 市场清单见 `marketplace.json`；插件清单见 `plugins/supervision-plan-review/.codebuddy-plugin/plugin.json`。
- 技能默认不内置固定 IMA 知识库 ID，使用者需在 IMA 中建立自己的「建筑规范及规程」类知识库后填入（未配置时自动走"网页兜底"模式）。
- 运行依赖 Python `python-docx`、`pdfplumber`（见 `requirements.txt`）；可选依赖 IMA 知识库连接器 `ima-mcp`。
