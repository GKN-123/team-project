#!/usr/bin/env python3
"""检查 PR 描述是否包含符合要求的改动备注。

规则（与 .github/pull_request_template.md 一致）：
1. PR 描述不能为空，整体不能太短。
2. 必须有「改动类型」小节，且至少勾选一项（- [x]）。
3. 必须有「这次改了什么」小节，且内容不少于 20 个字。

由 .github/workflows/pr-note-check.yml 在 PR 创建/编辑时调用；
检查不通过时 PR 会被分支保护拦下，无法合并。
"""

import os
import re
import sys

MIN_SECTION_CHARS = 20

REQUIRED_HEADING_TYPE = "改动类型"
REQUIRED_HEADING_SUMMARY = "这次改了什么"


def strip_comments(body):
    """去掉 HTML 注释（模板里的填写提示）。"""
    return re.sub(r"<!--.*?-->", "", body or "", flags=re.S)


def section_content(text, heading):
    """取某个标题下面的正文内容（到下一个标题为止）。"""
    pattern = r"^#{1,6}\s*" + re.escape(heading) + r".*?$\n(.*?)(?=^#{1,6}\s|\Z)"
    match = re.search(pattern, text, flags=re.M | re.S)
    return match.group(1) if match else None


def main():
    body = os.environ.get("PR_BODY", "") or ""
    text = strip_comments(body)
    problems = []

    if len(re.sub(r"\s", "", text)) < 40:
        problems.append("PR 描述太短了，请按模板把改动备注填写完整。")

    if not re.search(r"^#{1,6}\s*" + re.escape(REQUIRED_HEADING_TYPE), text, flags=re.M):
        problems.append("缺少「改动类型」小节，请使用仓库自带的 PR 模板。")

    if not re.search(r"^\s*[-*]\s*\[[xX]\]", text, flags=re.M):
        problems.append("「改动类型」里至少要勾选一项（把 `- [ ]` 改成 `- [x]`）。")

    content = section_content(text, REQUIRED_HEADING_SUMMARY)
    if content is None:
        problems.append("缺少「这次改了什么」小节，请写清楚这次的变化。")
    else:
        plain = re.sub(r"^\s*[-*]\s*", "", content, flags=re.M).strip()
        word_count = len(re.sub(r"\s", "", plain))
        if word_count < MIN_SECTION_CHARS:
            problems.append(
                "「这次改了什么」内容太少（当前 %d 个字，至少 %d 个字），"
                "请写清楚新增/修改/删除了哪些功能。" % (word_count, MIN_SECTION_CHARS)
            )

    if problems:
        print("❌ PR 备注检查未通过：")
        for item in problems:
            print("  - " + item)
        print("")
        print("请编辑 PR 描述，按模板补全后本检查会自动重新运行。")
        return 1

    print("✅ PR 备注检查通过。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
