# OpenDriveSanitize · ODS 1.0.0-draft.1

**Public review draft · 2026-12-15 · Apache-2.0**  
开放存储介质擦除与验收规范 · [中文规范](docs/SPEC.zh-CN.md) · [English specification](docs/SPEC.md) · [Review and release rules](docs/GOVERNANCE.md)

What evidence would let an auditor accept **Purge** for one particular drive? A fast firmware completion alone cannot answer that question. This project separates eligibility, execution, verification, validation, certificate issuance and delivery.

For a used SAS SSD, an unknown encryption history blocks the cryptographic route unless independently resolved. A qualified block erase may be evaluated separately. A pass for one drive never authorizes another. No real device or firmware has been approved in this draft.

**本文档不授权擦盘。** 发布内容限于判定规则和离线测试，不含设备操作命令。NIST SP 800-88 Rev. 2 是参考指南，ODS 是独立项目。合成用例通过不代表设备合规，也不构成 NIST 或 IEEE 认证。

## Reproduce the examples

Run from the repository root with Python 3.10 or later. No dependencies, network, elevated privileges or disk access beyond reading the sample file are needed.

~~~sh
python -B source/check.py
~~~

[Decision vectors](source/vectors.json) · [Offline test oracle](source/check.py) · [Example record](docs/example.json) · [Implementation handover](docs/HANDOVER.md)

The oracle accepts **synthetic normalized facts** only. It tests the decision boundary, not the truth of the underlying evidence. The Chinese specification controls in case of translation differences. Submit issues with synthetic or authorized, de-identified examples. Do not post customer data, real serials, private keys or raw media contents.

## License

Copyright 2026 eGoodsSupply. Original text, examples and software are offered under the [Apache License 2.0](LICENSE). External standards, third-party marks and linked material remain subject to their respective terms. This project neither distributes those works nor grants certification rights.
