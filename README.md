# Universal-Strategic-Intelligence-Skill

深度需求挖掘与战略情报工作协议（Claude Skill）：把模糊、野心大的问题，变成"已确认的需求 + 可检验的验证计划 + 可复用的沉淀"。

## 协议
1. 目标放大（不做最小改动 / 打补丁式方案）
2. 先复述目标与问题，确认前不执行
3. 一次一问，挖出：怎么做决定、信息从哪来、怎么检查结果
4. 表达不清时：先给 8–12 个专业术语，再用专业语言重写需求
5. 做深不做大：一手材料、方法工具、客观证据
6. 所有结论实证：已验证 / 推断 / 未验证，附可检验证据
7. 收尾：沉淀为可复用技能

## 目录
- `universal-strategic-intelligence/SKILL.md`：技能主体
- `universal-strategic-intelligence/references/`：问题库、证据分级、脱敏示例

## 安装
- Claude.ai：设置 → Capabilities → Skills → 上传 `universal-strategic-intelligence.skill`（或上传整个文件夹的 zip）
- Claude Code：`cp -r universal-strategic-intelligence ~/.claude/skills/`

## 测试
见 `CHANGELOG.md` 与 `evals/`（`python evals/check.py iter3`）。
