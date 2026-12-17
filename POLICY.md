# Disclosure policy

How I handle security bugs I find in software that isn't mine.

## Finding

- I only test in my own isolated lab, on software I've installed myself. I don't touch other
  people's servers, devices or accounts.
- I take a bug far enough to show it's real and what it affects. I don't build working attacks.

## Reporting

- I report privately, through whatever channel the vendor or maintainer asks for: their security
  policy, a private advisory, or a security contact address.
- A report covers what's affected, what happens, how to see it, and what I didn't test.
- If a project has its own rules for reports, I follow them.
- I don't report anything until I've reproduced it myself on a current version.

## Waiting

- Vendors get 90 days from the report before I publish anything, and longer if they're working
  on it and ask for more time.
- If I haven't heard back after two weeks, I'll follow up once on the same thread.
- If a bug's already being exploited, or the vendor publishes first, the timeline changes to match.

## Publishing

- Nothing shows up in this repo until the vendor has shipped a fix.
- While the fix is only in a beta or dev release, the entry sticks to the vendor's own
  description.
- A write-up comes later, once the fix is in a stable release and people have had time to
  update. I'll check with the vendor first.
- Write-ups explain how I found the bug and why it happened. They won't include
  proof-of-concept code, packet dumps or exact steps to reproduce.

## Credit

- Credit me as `ElLewcho` if you'd like to. I'm not after payment.
- If someone else found the same bug, they get credited too.
