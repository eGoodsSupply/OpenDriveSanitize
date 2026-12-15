# OpenDriveSanitize · Review and release rules

[English specification](SPEC.md) · [中文规范](SPEC.zh-CN.md)

1. **Proposal.** Open a public issue with the affected rule IDs, exact scope, source edition and page, observed counterexample, expected output and impact on existing results. Use synthetic cases or permission-cleared, irreversibly de-identified facts. Exclude serials, customer identifiers, secrets, internal paths, media contents and proprietary documents.
2. **Review.** Submit English text, Chinese translation, positive and negative fixtures and a migration note together. Contributions must be distributable under Apache-2.0. Disclose conflicts. A normative release needs two recorded independent non-author approvals covering domain evidence and implementation reproducibility. An unresolved safety objection blocks release. Draft publication is not approval.
3. **Versioning.** English controls. Patch releases clarify text without changing outcomes. Minor releases add compatible optional capabilities. Changed outcomes for the same pinned inputs or incompatible contracts require a new major version after 1.0. Pin profiles, decoder and validator versions and hashes independently. Never replace released fixtures in place.
4. **Release.** Publish test results, exceptions, versioned source, signed manifest, reviewer decisions and a change log. Freeze the release tag. A profile needs a named owner, evidence scope, expiration, review date and withdrawal procedure. Unknown, expired or revoked profiles cannot authorize new claims.
5. **Correction.** Suspend disputed profiles, identify affected records by digest and version, notify operators and publish a minimal advisory. Preserve original decisions. Link reassessments to originals. No automatic destructive replay. Use a private reporting channel for sensitive evidence. If unavailable, open a content-free contact request. No contributor may imply endorsement by an external standards body.

## 中文 · 评审与发布规则

1. 提案写明规则编号、精确范围、来源版本与页码、反例、期望输出及历史影响。仅提交合成或获准且不可逆脱敏的事实。排除序列号、客户标识、秘密、内部路径、盘内数据和受限文档。
2. 同时提交英文正文、中文译文、正反用例和迁移说明。贡献须允许 Apache-2.0 分发，披露利益冲突。正式发布需两位独立的非作者评审人记录批准，覆盖领域证据和实现复现性。安全异议未解决禁止发布。草案公开不代表获批。
3. 英文为准。补丁只澄清文字，次版本增加兼容可选能力。1.0 正式版后，相同锁定输入改变结论或破坏兼容须升主版本。配置、解码器和验证器分别锁定版本与摘要。禁止原位替换已发布用例。
4. 发布测试结果、例外、版本源码、签名清单、评审决定和变更记录，冻结标签。配置需负责人、证据范围、到期日、复审日和撤销流程。未知、过期或撤销配置禁止用于新声明。
5. 有争议的配置先暂停，按摘要和版本定位影响，通知运营人员并发布最小必要公告。保留原决定，关联复评。禁止自动重放破坏性操作。敏感证据仅走私密渠道，无渠道时公开请求联系且不附内容。禁止暗示外部标准机构背书。
