# 协作规范（CONTRIBUTING）

本仓库是 3 人小组的协作仓库。**所有改动都必须通过 Pull Request（PR）合并，`main` 分支已设置保护，不能直接 push。**

## 1. 整体流程

```
从 main 拉新分支  →  写代码提交  →  push 分支  →  开 PR（填改动备注）
      →  另外两位成员中任意 1 人 Approve  →  作者自己 Squash and merge  →  删除分支
```

## 2. 分支命名

| 类型 | 命名示例 | 说明 |
| --- | --- | --- |
| 新功能 | `feat/login-page-gkn` | feat/功能名-你的缩写 |
| 修改优化 | `refactor/header-style-gkn` | refactor/内容-你的缩写 |
| Bug 修复 | `fix/upload-crash-gkn` | fix/问题-你的缩写 |
| 文档 / 配置 | `docs/readme-gkn` | docs/内容-你的缩写 |

> 每次迭代开一个新分支，不要在同一个分支上长期堆不同功能的改动。

## 3. 提交信息（commit message）

格式：`类型: 简短说明`，例如：

- `feat: 新增登录页面`
- `fix: 修复上传图片崩溃`
- `docs: 补充接口说明`

## 4. PR 备注要求（重点）

创建 PR 时，仓库会自动带出模板（`.github/pull_request_template.md`），**必须填写**：

1. **改动类型**：至少勾选一项（新增功能 / 修改优化 / Bug 修复 / 文档配置）。
2. **这次改了什么**：逐条写清楚新增了哪些功能、修改了什么、删除了什么，不少于 20 个字。
3. **影响范围 / 自测情况 / 关联版本**：简单填写即可。

PR 创建或修改后，GitHub Actions 会自动运行「**改动备注检查**」：

- 通过 → 检查变绿，可以继续等审批。
- 不通过 → PR 被拦下无法合并，机器人会在 PR 里留言提醒；改好备注后检查会自动重新运行。

写备注的目的：让大家在 review 时知道这份改动是什么、为什么改，后面回溯版本时也有据可查。

## 5. 审批与合并规则

- **另外两位成员中任意 1 人点击 Approve 即可合并**；approve 的人不能是 PR 作者本人（GitHub 不允许自己批自己）。
- PR 作者自己点 **Squash and merge** 完成合并，合并后分支自动删除。
- **推送新提交会重置已获得的 Approve**（已开启 dismiss stale reviews），改完代码需要重新找人 Approve 一次。
- `main` 分支保护内容：
  - 必须 1 个审批（required_approving_review_count = 1）
  - 「改动备注检查」必须通过
  - 禁止直接 push / 强制 push / 删除分支
- 管理员（仓库所有者）保留应急绕过权限，用于处理仓库配置故障等特殊情况；**日常改动一律走上面的流程**。

## 6. 版本迭代

1. 每轮功能合并进 `main` 后，在 [CHANGELOG.md](CHANGELOG.md) 补一节版本记录（v0.1.0、v0.2.0 …）。
2. 需要发布里程碑时由管理员打 tag：`git tag -a v0.2.0 -m "第二版" && git push origin v0.2.0`。
3. 回看某个版本改了什么：看 CHANGELOG + 对应 tag 之间的 PR 列表。

## 7. 管理员：邀请组员（仅仓库所有者 GKN-123 需要做）

1. 打开 https://github.com/GKN-123/team-project/settings/access
2. 点 **Add people**，输入组员的 GitHub 用户名
3. 权限选 **Write**（可以建分支、开 PR、审批、合并），发送邀请
4. 组员在 GitHub 通知里点接受后即可协作

> 如果组员还没有 GitHub 账号，先注册再邀请。

## 8. 常见问题

**Q：PR 显示 "Expected — Waiting for status to be reported"？**
A：备注检查还没跑完或没触发，等 1 分钟左右；刚改完备注时检查会自动重跑。

**Q：Merge 按钮是灰的？**
A：检查三个条件：① 备注检查通过（绿勾）；② 已有 1 位别人 Approve；③ 没有冲突（有冲突先 `git pull origin main` 解决后再 push）。

**Q：可以直接把文件拖到 GitHub 网页上提交到 main 吗？**
A：不行，`main` 受保护。网页提交时选「Create a new branch for this commit and start a pull request」即可。

**Q：忘记开分支，直接在 main 上 commit 了怎么办？**
A：`git push` 会被拒绝，本地提交不会丢。执行 `git checkout -b feat/xxx` 把提交带到新分支，再正常 push、开 PR 即可。
