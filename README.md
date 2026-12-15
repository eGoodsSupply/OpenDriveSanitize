# OpenDriveSanitize · ODS 1.0.0-draft.1

**Public review draft · 2026-12-15 · Apache-2.0**
开放存储介质擦除与验收规范 · [English specification](docs/SPEC.md) · [中文规范](docs/SPEC.zh-CN.md) · [Review and release rules](docs/GOVERNANCE.md)

What evidence would let an auditor accept **Purge** for one particular drive? A fast firmware completion alone cannot answer that question. This project separates eligibility, execution, verification, validation, certificate issuance and delivery.

For a used SAS SSD, an unknown encryption history blocks the cryptographic route unless independently resolved. A qualified block erase may be evaluated separately. A pass for one drive never authorizes another. No real device or firmware has been approved in this draft.

**本文档不授权擦盘。** 发布内容限于判定规则和离线测试，不含设备操作命令。NIST SP 800-88 Rev. 2 是参考指南，ODS 是独立项目。合成用例通过不代表设备合规，也不构成 NIST 或 IEEE 认证。

## Reproduce the examples

Run from the repository root with Python 3.10 or later. No dependencies, network, elevated privileges or disk access beyond reading the sample file are needed.

~~~sh
python -B source/check.py
~~~

[Decision vectors](source/vectors.json) · [Offline test oracle](source/check.py) · [Example record](docs/example.json) · [Implementation handover](docs/HANDOVER.md)

The oracle accepts **synthetic normalized facts** only. It tests the decision boundary, not the truth of the underlying evidence. The English specification controls in case of translation differences. Submit issues with synthetic or authorized, de-identified examples. Do not post customer data, real serials, private keys or raw media contents.

## License

Copyright 2026 eGoodsSupply. Original text, examples and software are offered under the [Apache License 2.0](LICENSE). External standards, third-party marks and linked material remain subject to their respective terms. This project neither distributes those works nor grants certification rights.

## 中文说明

每盘分别审查适用资格、执行、核验、验收、签发与交付。回收 SAS SSD 的加密历史无从证明时，禁止仅凭固件快速完成就判为 Purge。合格的块擦除可另行评估。本版尚无获准的实盘配置。

[规范正文](docs/SPEC.zh-CN.md) · [评审与发布](docs/GOVERNANCE.md) · [开发交接](docs/HANDOVER.md) · [示例](docs/example.json)

如译文有歧义，以英文为准。用 Python 3.10 或更高版本在仓库根目录运行上方命令即可离线复现。仅使用合成数据，不要求管理员权限。用例验证判定逻辑，不能证明底层证据真实。请勿提交客户信息、真实序列号、密钥或盘内数据。

原创文档、示例和代码采用 Apache-2.0 许可。外部标准、商标和引用资料各自保留原有权利，本项目不授予认证资格。
