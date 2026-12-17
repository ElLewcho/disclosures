# Security disclosures

Security bugs I have found in other people's software, reported privately, and seen fixed.

Every entry here links to the vendor's own release notes or advisory, so you can check it
without taking my word for it. Nothing is listed until the vendor has shipped a fix.

I mostly look at audio software and the tools IT teams run: network protocols, file parsers,
plugins and admin consoles.

## Disclosures

<!-- index:start -->
| ID | Product | What | Reported | Fixed | Fixed in | Status |
| --- | --- | --- | --- | --- | --- | --- |
| [ELW-2026-001](advisories/2026/ELW-2026-001-ableton-link.md) | Ableton Link | Handling of malformed network messages | 2026-12-11 | 2026-12-17 (6 days) | [Link 5.0 beta 4](https://github.com/Ableton/link/releases/tag/Link-5.0b4) | Fixed (pre-release) |

1 disclosure across 1 vendor.
<!-- index:end -->

Status meanings:

| Status | Meaning |
| --- | --- |
| Fixed (pre-release) | The vendor has shipped a fix in a beta or development release. Details withheld. |
| Fixed | The fix is in a stable release. A write-up may follow. |
| Written up | A write-up explaining the bug is published in [`writeups/`](writeups/). |

## How this repo is organised

```
advisories/<year>/<ID>-<short-name>.md   one file per disclosure, the source of truth
writeups/<ID>-<short-name>.md            longer explanations, published after the fix has spread
templates/advisory.md                    copy this to start a new entry
tools/build_index.py                     rebuilds the table above from the advisory files
POLICY.md                                how I report and when I publish
```

Each disclosure gets an ID of the form `ELW-<year>-<number>`, numbered in the order the fixes
shipped. IDs never change and are never reused. If a CVE or vendor advisory ID exists, the entry
lists it too.

## What you will not find here

- Proof-of-concept code or step-by-step reproduction. Write-ups explain how a bug was found and
  why it happened, at a level that teaches the idea without handing over a working attack.
- Anything unfixed. Open reports stay between me and the vendor.

## Policy

See [POLICY.md](POLICY.md) for how I report, how long I wait, and what I publish.

## Contact

Open an issue on this repo for corrections. If you maintain something listed here and want an
entry changed, that works too.

## Licence

Text is [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The scripts in `tools/` are MIT.
See [LICENSE.md](LICENSE.md).
