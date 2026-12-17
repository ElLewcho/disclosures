# Disclosure policy

This is how I handle security bugs I find in software I do not own.

## Finding

- I test only in my own isolated lab, against software I have installed myself. I do not test
  other people's servers, devices or accounts.
- I prove each bug far enough to show it is real and what it affects. I do not build working
  attacks.

## Reporting

- I report privately to the vendor or maintainer, through the channel they ask for: their
  security policy, a private advisory, or a security contact address.
- A report says what is affected, what happens, how to see it, and what I did not test.
- I follow the project's own rules for reports, including rules about format and tooling.
- I report once I have reproduced the bug myself on a current version.

## Waiting

- I give the vendor 90 days from the report before publishing anything, and longer if they are
  working on it and ask for more time.
- If there is no reply after two weeks I follow up once on the same thread.
- If a bug is being exploited, or the vendor publishes first, the timeline changes to match.

## Publishing

- An entry appears in this repo only after the vendor has shipped a fix.
- While the fix is only in a beta or development release, the entry gives the vendor's own
  description and nothing more.
- A write-up follows once the fix is in a stable release and people have had time to update,
  and after asking the vendor whether they have any objection.
- Write-ups explain how the bug was found and why it happened. They never include
  proof-of-concept code, packet dumps or exact reproduction steps.

## Credit

- I am happy to be credited as `ElLewcho`. I do not ask for payment.
- If someone else found the same bug, they are credited alongside me.

## Not everything gets reported

Some findings need such unusual conditions that they are curiosities, not risks. I keep notes on
those and do not send them as vulnerabilities.
