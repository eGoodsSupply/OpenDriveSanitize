# OpenDriveSanitize · Implementation handover

**1.0.0-draft.1** · [Rules](SPEC.md) · [Governance](GOVERNANCE.md) · [Synthetic case](example.json)

Run **python -B source/check.py** at the repository root using Python 3.10+. Exit zero means every synthetic output matches exactly. In [vectors.json](../source/vectors.json) shallow-merge each patch over base. A nested value replaces the whole field. Each case has an independent expected result. The example uses a complete input without inheritance. Absent facts in production must never inherit test defaults.

Build the evidence collector, immutable attempt journal, verifier, acceptance service, signer and delivery queue as separate components. Keep the evaluator pure. In the fixture, required and ceiling are the policy minimum and evidenced maximum. mode and required_mode describe completed and mandated checks. Each gate is true only with all supporting evidence. ce lists CE1 through CE5 in order. Unknown is null. Readback covers required observations and persistence. A known mismatch is false. Positive cases target the stated required method only. A signature requires an approved result. Archive status records confirmed delivery independently.

The subset tests final decisions and address planning. It does not authenticate facts, validate signatures, approve profiles, operate hardware or produce certificates. Before deployment independently test power loss, swaps, interrupted verification, ambiguous terminal evidence, expired profiles, signer outage, duplicate delivery and archive readback. Require a reviewed hardware and firmware profile for every real claim. This release contains none.

## 中文 · 开发交接

在仓库根目录使用 Python 3.10 或以上版本运行 **python -B source/check.py**。退出码 0 表示合成用例全部精确匹配。每条用例独立将 patch 浅合并到 base，嵌套字段整体替换，对照期望结果。示例输入完整且不继承默认值。生产缺失证据严禁套用测试默认值。

分离采集、不可变尝试日志、核验、验收、签名和交付队列。判定函数保持纯计算。required 和 ceiling 为政策最低要求及有证据支持的上限。mode 与 required_mode 分别为实做和要求的核验级别。每项门槛只有完整证据支持才能为真，未知用 null。ce 按 CE1 至 CE5 排列。readback 包含要求的观测与持久化检查，确认不符为假。正例仅评估指定目标。批准后才可签名，归档另记实际交付。

子集只测终态与抽样地址，不认证输入、不验签、不批准配置、不操作设备、不生成证书。上线前独立验证断电、换盘、核验中断、终态不明、配置失效、签名中断、重复交付和归档回读。实盘声明须逐硬件和固件评审，本版无任何获准配置。
