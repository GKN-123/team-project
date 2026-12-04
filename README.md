# team-project

小组协作项目仓库（3 人小组）

> 仓库地址：https://github.com/GKN-123/team-project
> 协作规范：[CONTRIBUTING.md](CONTRIBUTING.md)　版本记录：[CHANGELOG.md](CHANGELOG.md)

## 项目简介

<!-- 待补充：项目名称、目标、技术栈、怎么运行 -->

| 项目信息 | 内容 |
| --- | --- |
| 项目名称 | 待补充 |
| 技术栈 | 待补充 |
| 运行方式 | 待补充 |
| 小组成员 | @GKN-123、待补充、待补充 |

## 协作规则（三条，必须遵守）

1. **一切改动都走 Pull Request（PR）**：`main` 分支已开启保护，不允许直接 push。
2. **每个 PR 必须写改动备注**：写清楚这次「新增了哪些功能 / 修改了什么 / 修复了什么」。仓库自带 PR 模板，按模板填全即可，**漏填会被自动检查拦下，PR 无法合并**。
3. **另外两位成员中任意 1 人 Approve（同意）后**，由 PR 作者自己点 **Squash and merge** 合并到 `main`。

> 以上规则由 GitHub 分支保护强制生效：`main` 必须 1 个审批 + 「改动备注检查」通过才能合并，同时禁止强制推送和删除分支。

## 每个人怎么开始（三步）

```bash
# 1. 克隆仓库
git clone https://github.com/GKN-123/team-project.git
cd team-project

# 2. 从最新的 main 开自己的分支（命名：feat/xxx、fix/xxx + 自己的缩写）
git checkout main
git pull
git checkout -b feat/login-page-gkn

# 3. 改代码 → 提交 → 推送 → 到 GitHub 点「Compare & pull request」
git add .
git commit -m "feat: 新增登录页面"
git push -u origin feat/login-page-gkn
```

推送后打开 https://github.com/GKN-123/team-project/pulls ，点 **New pull request**（或页面上的 **Compare & pull request**），按模板写好备注 → 创建 PR → 在群里 @另外两人中任意一位来 Approve。

对方 Approve、检查变绿之后，作者自己点 **Squash and merge** 即完成合并（分支会自动删除）。

## 版本迭代

每完成一轮功能、合并进 `main` 后，在 [CHANGELOG.md](CHANGELOG.md) 里补一节版本变更（v0.1.0、v0.2.0 …），并把每轮的 PR 备注作为改动依据。需要里程碑时由管理员打 tag：`v0.2.0`、`v0.3.0` …，方便随时回溯「每个版本改了什么」。

## 目录结构

```
.
├── README.md                        # 项目说明（本文件）
├── CONTRIBUTING.md                  # 协作规范（分支、提交、PR、审批、合并）
├── CHANGELOG.md                     # 版本变更记录
├── .github/
│   ├── pull_request_template.md     # PR 备注模板（必填）
│   └── workflows/pr-note-check.yml  # 自动检查 PR 备注是否填写
└── scripts/
    └── check_pr_note.py             # 备注检查逻辑
```

## 管理员待办

- [ ] 在 [Settings → Collaborators](https://github.com/GKN-123/team-project/settings/access) 邀请另外两位组员，权限选 **Write**
- [ ] 补充上方「项目简介」和成员信息
