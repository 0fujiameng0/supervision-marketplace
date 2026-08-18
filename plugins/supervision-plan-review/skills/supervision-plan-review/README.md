# 监理方案审核技能（supervision-plan-review）

基于"知识库优先、网页兜底"的施工方案深度条款比对审核技能。覆盖施工组织设计、专项施工方案、
危大工程安全专项方案、安全应急预案四类审核场景，输出结构化 Word 审核意见书。

## 一、目录结构

```
supervision-plan-review/
├── SKILL.md                  # 技能核心指令（工作流、知识库规则、输出规范）
├── README.md                 # 本文件
├── requirements.txt          # Python 依赖
├── scripts/
│   ├── extract_scheme.py     # 通用方案抽取（docx/pdf → txt）
│   └── generate_review.py    # findings.json → Word 审核意见书
└── references/
    ├── website_list.md       # 权威网站查询清单（v2 扩展版，含分类与备注）
    ├── audit_checklists.md   # 四类方案审核要点
    └── word_template_spec.md # Word 输出格式规格
```

## 二、安装 / 启用

**方式 A：用户级（推荐，跨项目可用）**
把整个 `supervision-plan-review/` 文件夹放入：
```
Windows: C:\Users\<你的用户名>\.codebuddy\skills\
macOS/Linux: ~/.codebuddy/skills/
```
放入后即被 CodeBuddy 识别，可在对话中通过"审核这份方案"等表述触发，或从技能中心调用。

**方式 B：项目级（仅某项目可用）**
放入某项目的 `.codebuddy/skills/` 目录。

**方式 C：市场发布（大范围分发）**
发布到 CodeBuddy 市场后，他人从市场一键安装。

## 三、Python 依赖

抽取/生成脚本依赖 `python-docx`、`pdfplumber`：
```bash
pip install -r requirements.txt
```
推荐用 CodeBuddy 托管的 Python venv：
```
C:\Users\<用户名>\.codebuddy\binaries\python\envs\default\Scripts\python.exe
```

## 四、IMA 知识库配置（重要）

本技能默认不内置固定知识库 ID，需在 IMA 中建立自己的「建筑规范及规程」类知识库并上传规范后，将 ID 填入 SKILL.md 第二节（原作者私有库 ID 已移除，避免误指向他人账号）。
**其他人使用时**：
1. 在 IMA 中建立自己的「建筑规范及规程」类知识库，上传相关规范；
2. 调用 `search_knowledge` 时把 ID 改为自己的库 ID；
3. **若未配置知识库**，技能自动转入"网页兜底"模式——仅凭 `references/website_list.md`
   的权威网站清单即可完成审核，权威来源由"知识库全文"降级为"政府官网网页"，其余流程不变。

## 五、典型用法

```
用户：帮我审核这份专项施工方案 @xxx.docx
（技能自动：抽取全文 → 检索知识库/网页 → 逐条比对 → 生成 findings.json → 输出 Word）
```

手动调用脚本：
```bash
python scripts/extract_scheme.py "方案.docx"
# 整理审核结果写入 findings.json（结构见 SKILL.md）
python scripts/generate_review.py findings.json
```

## 六、复制给他人

本技能是纯文件夹，复制即用：
- 把 `supervision-plan-review/` 整个文件夹发给对方，对方按"二、方式 A/B"放入即可；
- 对方只需按"四"配置自己的知识库 ID（或直接用网页兜底），无需其它依赖；
- 审核意见书署名默认"陈守正"，如需改名医改 `generate_review.py` 中"监理方案审核工程师"字样，
  或后续在 SKILL.md 中参数化。
