# 把「监理方案审核技能」上传到 GitHub（纯中文图文指南）

你英文不太好也没关系，照着点就行。最推荐用 **GitHub Desktop**——这是 GitHub 官方出的图形软件，带简体中文，全程鼠标点击，不用记英文命令、不用敲代码。

---

## 准备工作（一次性）
- 你已经有 GitHub 账号，并且已经在 CodeBuddy 里授权过（说明账号是好的，直接用）。
- 到 `desktop.github.com` 下载 GitHub Desktop。安装过程中语言选「简体中文」。

---

## 第一步：把文件夹放进你的电脑
1. 从对话里下载我给你的 `supervision-marketplace.zip`。
2. 把它解压到一个好找的地方（比如「桌面」）。
3. 解压后你会看到一个文件夹 `supervision-marketplace`，里面**已经包含 `.git` 和全部文件**，不用你自己建仓库，直接用它。

---

## 第二步：用 GitHub Desktop 打开这个文件夹
1. 打开 GitHub Desktop。
2. 顶部菜单点 **File（文件）→ Add Local Repository（添加本地仓库）**。
3. 弹窗里点 **Choose…（选择…）**，选中你刚解压的 `supervision-marketplace` 文件夹。
4. 点 **Add Repository（添加仓库）**。

---

## 第三步：发布到 GitHub（关键一步）
1. 打开后，右上角会出现一个 **Publish repository（发布仓库）** 按钮，点它。
2. 在弹出的窗口里填写：
   - **Name（名称）**：填 `supervision-marketplace`（建议就用这个，别改）
   - **Description（描述）**：随便写，比如「监理方案审核技能」
   - **⚠ 关键**：下面有个 **Keep this code private（保持私有）** 的勾选框，**一定不要勾选**（仓库必须公开，否则 CodeBuddy 拉取不到）
   - 确认账号是你自己的
3. 点 **Publish repository（发布仓库）**。
4. 等进度条走完，就发布成功了。

---

## 第四步：拿到仓库地址
- 发布成功后，GitHub Desktop 上方会显示这个仓库。点 **View on GitHub（在 GitHub 上查看）** 可以打开网页。
- 网页地址栏里那串就是你的「市场地址」，形如：
  `https://github.com/你的用户名/supervision-marketplace`
- 复制这个地址备用。

---

## 第五步：在 CodeBuddy 里添加市场
1. 打开 CodeBuddy 客户端 → **设置 → 插件 / 市场 → 添加市场**。
2. 把上一步复制的地址粘贴进去，确认。
3. 市场列表里出现 `supervision-plan-review`，点「安装」即可。
4. 没有配置 IMA 知识库时会自动走「网页兜底」，不影响正常使用。

---

## 备选方案：不想装软件？用 zip 直链（连 GitHub 网页都不用进）
- 把 `supervision-marketplace.zip` 传到任意能生成下载链接的地方（微信文件传输、对象存储、或 GitHub 的 Release 都行）。
- 拿到这个 zip 的**直接下载链接**（链接以 `.zip` 结尾）。
- CodeBuddy「添加市场」时选 **zip 通道**，填入这个链接即可，效果和上面完全一样。

---

## 两个最容易踩的坑
- **仓库必须公开**：第三步里「Keep this code private」千万别勾，不然 CodeBuddy 添加市场会拉取失败。
- **仓库名随意**：用 `supervision-marketplace` 最省事；改了名字也没关系，但第五步填地址时要用你实际填的那个名字对应的地址。

---

## 进阶备选：命令行版（如果你更习惯复制粘贴命令）
在 `supervision-marketplace` 文件夹里打开终端，逐行复制粘贴（把 `<>` 里的内容换成你自己的）：

```
git remote add origin https://github.com/<你的用户名>/supervision-marketplace.git
git branch -M main
git push -u origin main
```

> 推送时如果让你输入密码，请填 GitHub 的 **Personal Access Token（访问令牌）**，不是网页登录密码。令牌在 GitHub 网页「Settings → Developer settings → Personal access tokens」里生成，勾选 `repo` 权限即可。

---

## 补救：如果不小心勾成了「私有」怎么办
发布时误选了 Keep this code private，仓库变成私有，CodeBuddy 添加市场会拉取失败。**不用重新上传**，把可见性改回公开即可（即时生效，内容不动）：

1. 浏览器打开 `github.com`，进入你的 `supervision-marketplace` 仓库。
2. （想看中文界面）点右上角头像 → **Settings** → 左侧 **Appearance** → 最下方 **Language** 选「简体中文」并保存。
3. 进仓库后点顶部 **Settings（设置）**。
4. 页面拉到最底部 **Danger Zone（危险区域）**。
5. 找到 **Change repository visibility（更改仓库可见性）** → 点 **Change visibility**。
6. 选 **Public（公开）**，按提示输入仓库名 `supervision-marketplace` 确认。
7. 改完后直接去 CodeBuddy 添加市场填地址即可，文件不用重新上传。

命令行备选（本机装了 `gh` 工具时）：
```
gh repo edit 你的用户名/supervision-marketplace --visibility public
```
