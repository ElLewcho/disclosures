# Disclosures

Security bugs I've found in other people's software, reported privately, and seen fixed.

Every entry links to the vendor's own release notes or advisory, so you don't have to take my
word for any of it. Nothing gets listed here until a fix has shipped.

I mostly poke at audio software and the kind of tools IT teams run: network protocols, file
parsers, plugins and admin consoles.

## The list

<!-- index:start -->
| ID | Product | What | Reported | Fixed | Fixed in | Status |
| --- | --- | --- | --- | --- | --- | --- |
| [ELW-2026-001](advisories/2026/ELW-2026-001-ableton-link.md) | Ableton Link | Handling of malformed network messages | 2026-12-11 | 2026-12-17 (6 days) | [Link 5.0 beta 4](https://github.com/Ableton/link/releases/tag/Link-5.0b4) | Fixed (pre-release) |

1 disclosure across 1 vendor.
<!-- index:end -->

What the statuses mean:

| Status | Meaning |
| --- | --- |
| Fixed (pre-release) | There's a fix in a beta or dev release. I'm keeping the details back for now. |
| Fixed | The fix is in a stable release. A write-up might follow. |
| Written up | There's a write-up in [`writeups/`](writeups/) explaining the bug. |

## How it's laid out

```
advisories/<year>/<ID>-<short-name>.md   one file per disclosure, the source of truth
writeups/<ID>-<short-name>.md            longer explanations, once the fix has had time to spread
templates/advisory.md                    copy this to start a new entry
tools/build_index.py                     rebuilds the table above from the advisory files
POLICY.md                                how I report and when I publish
```

Each disclosure gets an ID like `ELW-<year>-<number>`, numbered in the order the fixes shipped.
IDs don't change and don't get reused. If there's a CVE or a vendor advisory ID, that's listed too.

## What you won't find here

- Proof-of-concept code or step-by-step instructions. The write-ups cover how I found a bug and
  why it happened, enough to learn from without being a ready-made attack.
- Anything that isn't fixed yet. Open reports stay between me and the vendor.

## Policy

[POLICY.md](POLICY.md) covers how I report, how long I wait, and what I publish.

## Contact

Spotted a mistake? Open an issue. Same goes if you maintain something listed here and want an
entry changed.

## Licence

Text is [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The scripts in `tools/` are MIT.
Details in [LICENSE.md](LICENSE.md).
