# ODS 1.0.0-draft.1 · Media sanitization and acceptance

**2026-12-15 · Request for public review · English controls** · [简体中文](SPEC.zh-CN.md)

The unit of acceptance is **one identified physical medium in one disposition case**. Answer four questions separately. Did the device complete this attempt? Is the evidence trustworthy? Does the outcome meet the required protection level? Has the certificate been issued and delivered? Success at one stage does not imply success at another.

## 1. Scope and authority

This profile covers authorized sanitization of entire magnetic HDDs and flash SSDs intended for potential reuse over SCSI/SAS, ATA/SATA and NVMe. Virtual volumes, cloud services, tenants of shared arrays, tape, degaussing, physical destruction and file-level deletion are out of scope. Multi-namespace, multi-LUN, hybrid, multipath or bridged devices require a proven physical boundary and full coverage. This project supplies no device-writing utility and approves no production hardware.

MUST and MUST NOT define ODS conformance. SHOULD identifies a recommendation. MAY identifies an option. Policy, contract and applicable law may impose additional restrictions. The implementation MUST satisfy all applicable requirements or withhold release. The ODS gates below are project decisions. They do not purport to quote mandatory NIST language.

| Basis | Meaning for a reviewer | ODS control |
|---|---|---|
| [NIST SP 800-88 Rev. 2 §3.1.2, p. 10](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-88r2.pdf#page=19) | Purge seeks to make recovery of target data infeasible even with state-of-the-art laboratory techniques while leaving potential for reuse | Dedicated overwrite, block erase and cryptographic erase are candidates. Interface, name and speed do not establish a grade |
| [§3.2, pp. 11–16](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-88r2.pdf#page=20) and [NIST FAQ Q9](https://csrc.nist.gov/files/pubs/sp/800/88/r2/final/docs/sp800-88r2-faq.pdf#page=4) | Cryptography, data history and key treatment | Additional CE gates in §5 |
| [§4.4, p. 23](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-88r2.pdf#page=32) | Use IEEE 2883 or an appropriate standard accepted by organizational policy | Record the edition, applicable clause, policy approval and evidence per profile |
| [§4.5, pp. 24–25](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-88r2.pdf#page=33) | Verify execution and validate effectiveness separately. Elaborate sampling is generally unnecessary unless policy requires it | Retain both decisions and the applicable readback policy |
| [§4.6 and Appendix C](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-88r2.pdf#page=34) | Document each medium | Distinguish customer copy, accountable record, signatures and archive |
| [Appendix B, p. 35](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-88r2.pdf#page=44) | Similar command names need not imply equivalent sanitization | Qualify the implementation and transport path |

Reviewers MUST check the applicable official edition and corrections of [IEEE Std 2883-2022](https://standards.ieee.org/ieee/2883/11786/) or the approved alternative. [SNIA slides 35–37](https://www.snia.org/sites/default/files/Security-Summit/2022/SNIA-SSS22-Hatfield-IEEE-2883-Standard.pdf#page=35) explain simple versus dedicated overwrite. This draft has not undergone a clause-by-clause IEEE conformity assessment. An ODS decision conveys no NIST, IEEE or regulatory certification.

## 2. Invariants

**ODS-01 · Authority.** Before execution require owner authorization, target scope, sensitivity or controlled reference, planned destination, required method, verification policy, accountable roles and applicable standard. This profile assesses Clear or Purge. Refer Destroy requirements elsewhere. An organization MAY pre-approve signed automation policies. Expired rules, ambiguity, missing authorization or missing policy MUST block initiation.

**ODS-02 · Identity.** Allocate one case_id per physical medium and a unique attempt_id per execution. Preserve manufacturer, exact model and variant, firmware, original serial, available WWN/NAA/EUI/NGUID identifiers with scope and provenance, capacity, logical and physical block sizes, path and controller. Neither a slot, disk number, namespace ID, proxy serial nor a duplicate serial alone suffices. Deduplicate paths to a physical target. Reconcile at selection, before execution, after completion and against the sealed record before issue. Hot swap, reset or remapping suspends automatic release. A later certificate MUST bind to the verified attempt rather than a fresh lookup of the slot.

**ODS-03 · Isolation.** Exclude system, boot, in-use, shared and unauthorized media. Require exclusive device ownership and interprocess exclusion. Persist intent before execution. Connectivity failures MUST NOT trigger device actions. Preserve per-drive outcomes, monotonic event order, elapsed time and UTC timestamps.

**ODS-04 · Evidence.** Each predicate has one of four states. Proven, disproven, unknown, or documented not applicable. Missing, unparseable and blocked evidence are unknown. Only explicit profile exceptions permit not applicable. Preserve the rationale. Conflicting evidence blocks release pending qualified review. Never treat null as success.

## 3. Candidate techniques

This is an ODS eligibility table, **not a vendor guarantee**. Every route also requires §§4–8. Firmware describes the executor. SAS describes a connection. A SATA device behind a SAS HBA requires evidence of the actual ATA technique. Record both the request and the technique performed. Unknown translation blocks Purge.

| Code | Technique | Candidate medium | Additional proof |
|---|---|---|---|
| SCSI-CE | SCSI SANITIZE Cryptographic Erase | HDD or SSD | All CE gates |
| SCSI-BE | SCSI SANITIZE Block Erase | Flash SSD | Physical erase includes target-bearing retired, remapped and reserve areas |
| SCSI-OW | SCSI SANITIZE Overwrite | Magnetic HDD | Approved physical coverage, pass requirements and exception treatment |
| ATA-CE / ATA-BE / ATA-OW | Corresponding ATA Sanitize techniques | CE either, BE flash, OW magnetic | Actual ATA path, final status and corresponding coverage |
| NVME-CE / NVME-BE | NVMe Sanitize | Flash SSD | Controller, subsystem, namespace and cache scope |
| HOST-ZERO / WRITE-SAME-ZERO | Explicit zero overwrite | Clear candidates only | Complete addressable scope, no skipped writes, persistence and required pattern check |

This draft excludes flash overwrite from Purge. Ordinary FORMAT UNIT, deletion, TRIM/UNMAP, factory reset, opaque OS resets, ATA Security Erase, PSID Revert and Format NVM have no automatic mapping. Unlisted techniques need separate review. This is a conservative project scope.

**A counterexample.** [Seagate's public matrix](https://www.seagate.com/support/secure-erase-matrix/) categorizes its Sanitize Overwrite as Clear. A generic candidate table MUST NOT override such a restriction. Withhold Purge absent superseding device-specific evidence and policy reapproval. Block formats such as 512, 512e, 520, 528, 4Kn and 4160 affect addressing, path and scope. Changing format never upgrades a method.

## 4. Qualification and coverage

Every approved profile MUST document all of the following.

1. Profile ID, version, content digest, issuer, independent reviewer, approval date, review deadline, revocation state and supersession.
2. Media, exact model, OEM variant, part number where relevant, exact firmware or validated enumerated set, controller, bridge and protocol semantics. Default to exact matches. Firmware prefix matching is insufficient.
3. Technique, maximum approved method, standard and clause reference, dated vendor document with page, link and digest, claims, restrictions, independent test report and review. Do not redistribute restricted material.
4. Expected terminal, progress and failure semantics, proof of freshness, treatment of reset and power loss, permitted readback behavior and known limitations. An advertised capability shows only potential support.
5. A coverage ledger for current and former addressable space, remapped and retired cells, spares, overprovisioning, hidden areas, persistent caches, target-bearing metadata, other LUNs, namespaces and key domains. Document inclusion and mechanism or justified exclusion for each. Current LBA count alone cannot define physical scope.

Purge requires a technical basis, credible implementation assurance and independent qualification review. Logical reads cannot prove physical coverage. An explicit Clear-only ceiling, a known gap or a revoked profile rejects the route. Missing documentation, an unqualified firmware revision or an unknown mapping makes the evidence insufficient. The draft production registry is empty. Synthetic fixtures MUST NOT be loaded as approvals.

## 5. Cryptographic erase gates

Every CE gate requires affirmative evidence. Speed, an SED label, access without a password and changed samples cannot waive a gate.

| ID | Predicate | Evidence example |
|---|---|---|
| CE1 | Since the last appropriate sanitization all target sensitive data was encrypted before its first write. No plaintext history remains | Mandatory always-on encryption for the exact device lifetime or continuous deployment and sanitization history |
| CE2 | Algorithm and mode provide at least 128 bits of security. Generation entropy, derivation and wrapping meet applicable requirements | Module design and assessment. For US federal use under this guidance verify current FIPS 140 module validation, version, approved mode and boundary |
| CE3 | All ranges, bands, caches and past generations are covered by the affected key hierarchy | Mapping of data keys, wrapping keys and derivation roots to data domains, without actual key material |
| CE4 | Every usable decryption path is irrecoverable. Target keys and applicable copies are permanently sanitized by required zeroization, including backup, escrow, external and recovery paths | Lifecycle evidence, implementation assurance and disposal attestations for external copies |
| CE5 | This attempt has a fresh successful terminal result. Policy accepts residual risks for cryptographic strength, key treatment and the confidentiality lifetime | Approved profile, terminal records and accountable decision |

Sufficient proof of mandatory lifetime encryption can resolve an otherwise unknown custody history. Without such proof, unknown history on a used drive blocks CE acceptance. Known prior plaintext rejects CE. Password changes, lock removal or creation of a new key alone do not establish disposition of old keys.

## 6. Verification

### 6.1 Execution evidence

Preserve a baseline and durable intent. Capture start, progress if available, and a terminal or unknown state in sequence. Request acknowledgement, progress at 100%, readiness, elapsed time and a successful tool exit are individually insufficient.

| Path | Required evidence | Invalid inference |
|---|---|---|
| SCSI / SAS | Actual family and technique, synchronous completion or asynchronous state sequence, status and sense evidence, failure mode and reset history | Link up or ready implies completion |
| ATA / SAT | Actual ATA method and status, transport fidelity, completion and failure indicators, timeout and reset history | A bridge acknowledgement proves drive completion |
| NVMe | Subsystem identity, actual technique, before/after sanitize log and completion semantics, failures and scope | An old success log or empty namespace proves a whole-device outcome |

Completion semantics MUST come from the qualified profile and bind to the attempt. Without a device job ID, require an exclusive interval, baseline and attributable transition or synchronous completion for this request. If stale success cannot be excluded, the result is unknown. Inspect health, anomalies, device errors, unhandled locations, path warnings and gaps in logging. A verified execution still requires validation.

### 6.2 Readback policy

All modes require §6.1. These modes are ODS engineering choices. Policy requiring FULL cannot silently fall back to SAMPLE or STATUS.

- **STATUS** uses device completion and corroborating evidence only where both policy and profile explicitly allow it.
- **SAMPLE** uses a deterministic stratified plan for each declared address domain. N is its positive block count. Policy fixes a budget B ≥ 1. Let k = min(N,B). For zero-based stratum i use [floor(iN/k), floor((i+1)N/k)). Compute SHA-256(seed || uint64be(i)), interpret as an unsigned big-endian integer, reduce modulo stratum length and add the lower bound. Generate and seal a fresh 32-byte seed per domain before execution. Add first and last blocks and mandated boundaries, deduplicate and sort. Record N, logical block size, domain, seed, budget, plan and actual counts. Reproducibility confers no statistical guarantee.
- **FULL** reads every host-addressable block of every target domain. Reconcile ranges and byte lengths and preserve exceptions and gaps. This cannot raise the technique ceiling.

Host overwrite requires actual write coverage, persistence and comparison with the prescribed pattern. Device overwrite follows qualified pattern semantics. CE and BE have no universal zero requirement. Interpret zeros, deallocation or indeterminate reads only under the profile. Changed pre/post samples are corroborative only. Confirmed surviving target data rejects the attempt. Short reads, failures and changed domains block release until resolved. Never include user sectors, reversible samples or keys in a public record.

## 7. Validation and precedence

An accountable validator or expressly authorized organizational policy MUST evaluate qualification, method suitability, all verification evidence, anomalies, sensitivity and residual risk. A policy requiring independent people or dual approval cannot be satisfied by two flags from one process. Automation cannot supply missing personal signatures.

| Priority | Condition | Decision | Permitted claim |
|---|---|---|---|
| 1 | Tampering, identity conflict, explicit failure, known surviving data, prohibited condition or rejection | FAILED | None |
| 2 | Confirmed stopped, incomplete and no longer executing | STOPPED | None |
| 3 | Unsupported technique or known unsupported medium combination | UNSUPPORTED | None |
| 4 | Unknown evidence, unqualified configuration, uncertain completion, missing required check or pending acceptance | INCONCLUSIVE | None |
| 5 | Every gate passes, actual technique meets target and acceptance is explicit | PASSED | Only the method actually assessed and approved |

RUNNING is not a final decision. A stop request alone leaves an active firmware operation unresolved. Neither a reset nor a restart converts unknown to success. Recovery MAY re-identify, read status, review evidence and resume delivery. Never replay destructive work automatically. A different technique requires a newly qualified linked attempt. Preserve failures. A Clear result cannot release a Purge case. Additional zeros do not retroactively validate a CE claim.

The [offline oracle](../source/check.py) covers a normalized subset with [vectors](../source/vectors.json). A true input represents separately established evidence. Production MUST NOT trust self-asserted flags.

## 8. Certificates, delivery and independent review

**Separate outcomes.** Persist execution, verification, validation, assessed_method, certificate and archive separately. Issue a final certificate only after PASSED, complete evidence and accountability, applicable policy and valid signatures. Use PENDING_SIGNATURE for missing signatures and PENDING_ARCHIVE for incomplete delivery. Archiving cannot change physical effectiveness. Hold delivery when the contract requires archiving. A non-pass may receive only an unmistakable non-success record.

**Controlled record.** Retain make, model, SN, applicable asset ID, media, source, classification as required, destination, times, performer, verifier, validator, software and version, method, technique, verification method, exceptions and reasoning. For a complete §4.6 record preserve verifier and validator names, titles, dates, locations, contact information and signatures. A customer PDF without visible signature boxes may bind a restricted record by immutable reference. An organizational seal alone cannot replace required individual signatures. Supply the authorized complete record where required. Do not label a partial summary a complete NIST certificate.

**Binding.** Include case_id, attempt_id, device reference, contiguous sequence, UTC, monotonic elapsed time, state, origin, evidence digest and previous event digest in each event. Hash the UTF-8 [RFC 8785](https://www.rfc-editor.org/rfc/rfc8785) canonical event body with SHA-256. The first prior digest is 64 zero characters. Reject duplicate keys, floating point and ambiguous timestamps. Encode large counters as decimal strings. The signed manifest MUST bind event count, final digest, device, assessment, policy and profile versions and digests, attachment inventory and certificate ID. Sign the manifest, then cover it and required redacted attachments with the PDF signature. Keep the resulting PDF digest in a separate delivery receipt to prevent circular hashing. Never embed long-term signing keys in clients.

**Review.** Independently check trust anchors, signature coverage and later revisions, time and revocation, attachment hashes, event order and chain, identity, profile validity, decision and responsible parties. Report integrity, signature trust, evidence sufficiency and policy acceptance separately. Mark unavailable evidence as unverified. Corrections require new linked IDs and revocation history. Minimize public disclosure. Never publish customer information, full serials or logs.

**Automatic archive.** Persist first and enqueue automatically. Deduplicate by organization, event and digest. Require confirmation of location, byte count and readback digest before marking archived. After restart, resend the same signed artifact only. Never reevaluate or repeat device operations merely for delivery. Apply organizational retention, chain of custody, accountability and expiry controls.

## 9. Acceptance examples and release limits

| Case | Required disposition |
|---|---|
| Used SAS SSD, seconds-long CE, only capability and changed samples | INCONCLUSIVE, no Purge |
| Same SSD independently qualified for BE, full scope, fresh terminal, anomalies resolved and validation accepted | A new attempt may qualify for Purge. No extra host overwrite unless policy demands it |
| Dedicated SAS HDD overwrite succeeds, vendor limits it to Clear | Reject Purge, hold case, no silent downgrade |
| SAS 520 drive behind a bridge exposing only an unverified logical volume | Unknown physical scope, hold |
| NVMe log shows only the preceding attempt | INCONCLUSIVE |
| Complete verified host zeros with Purge required | Does not satisfy Purge |
| Validation accepted, signing service offline | Preserve outcome, wait for signing, no unsigned success certificate |

Production qualification requires an applicable clause review, vendor evidence, independent laboratory assessment, fault injection, power interruption and device swap tests and organizational approval. Examples test semantics only. They cannot reclassify historical records.
