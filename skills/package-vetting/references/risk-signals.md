# Risk signals reference

Read this when you need the detail behind a verdict, or when the target is not an npm/PyPI/crates package.

## Contents
1. Attack patterns to recognise
2. Thresholds (rules of thumb)
3. Per-target checklists
4. Safe-install mitigations

## 1. Attack patterns to recognise
- **Typosquatting**: a name one edit away from a popular one (`reqeusts`, `crossenv` vs `cross-env`, `python3-dateutil`). Also separator swaps (`-`, `_`, `.`) and scope tricks (`@types/` vs `@type/`).
- **Slopsquatting / hallucinated names**: a name that an AI or tutorial invented. Nonexistent today means an attacker can register it tomorrow. If the package does not exist, say so and find the real one.
- **Dependency confusion**: an internal package name that is also published publicly with a higher version number.
- **Account takeover / hijack**: a long-lived, popular package whose newest release suddenly adds an install script, obfuscated code, a new maintainer, or network calls. Check the diff of the last release and the date of the maintainer change.
- **Malicious new dependency**: the package itself is clean but a recently added dependency is not. Always glance at the dependency list.
- **Protestware / sabotage**: the maintainer deliberately breaks or wipes things for political reasons or as protest. Look at recent issues.
- **Install-time execution**: npm `preinstall`/`install`/`postinstall`, Python `setup.py` code, Rust `build.rs`, Docker `ENTRYPOINT`, `curl | sh`. This runs before the user has used the library at all.
- **Fake popularity**: purchased stars, inflated download counts from CI loops, many near-identical forks. Compare stars with age, issue quality and number of distinct contributors.
- **Abandonment**: no release for 2+ years, unanswered security issues, deprecated dependencies. Not malware, but a growing risk.

## 2. Thresholds (rules of thumb, not laws)
| Signal | Green | Yellow | Red |
|---|---|---|---|
| Age | > 1 year | 1–6 months | < 30 days |
| Weekly downloads | > 10k (npm/PyPI) | 1k–10k, or niche | < 1k *and* other flags |
| Maintainers | org or known person, > 1 | single, identifiable | anonymous, new account |
| Versions | many, steady cadence | few | exactly 1 |
| Repo | linked, active, real issues | linked, quiet | missing or doesn't match package |
| Install scripts | none | present and readable | obfuscated / network / reads secrets |
| Advisories | none for this version | patched older ones | listed as malware |

Context matters: a 2-week-old package from a well-known company is fine; a 2-week-old package from nobody that does something common is not. A niche tool for a rare file format may legitimately have 300 downloads a week.

## 3. Per-target checklists
**GitHub repo / "clone and run"**: stars vs age, contributors, last commit, open vs closed issues, are there releases/tags, read the install/build script and `Makefile`/`setup` before running anything, check for committed binaries or minified blobs, check the owner's profile age.

**Docker image**: official or verified publisher? pull count, last update, Dockerfile available and matches the image, base image, does it run as root, does the entrypoint download things at start, mounted volumes and `--privileged` requests.

**MCP server / AI tool / agent skill**: it can read what the agent reads and act with the agent's permissions, so it is higher risk than a normal library. Check what tools and scopes it requests, whether it calls out to a remote server and sends your data, whether the source is public and matches what's published, publisher reputation, prompt-injection exposure (does it fetch untrusted content and feed it to the model?).

**Browser extension**: permissions requested (`<all_urls>`, `webRequest`, `cookies`, `clipboardRead`), user count and rating history, recent ownership change, privacy policy, whether the code is minified/obfuscated.

**curl | sh / installer script**: download the script first, read it, check the domain is the official one, prefer package-manager installs with checksums/signatures.

**Homebrew / apt / cargo binaries**: official tap or repo? checksum/signature present? maintainer listed on the project's own website (cross-check the website, not only the package page)?

## 4. Safe-install mitigations (when the user insists or the verdict is yellow)
- Pin an exact version; use a lockfile; verify hashes (`pip --require-hashes`, `npm ci`).
- `npm install --ignore-scripts` (then run only the scripts you have read); `pip install --only-binary :all:` to avoid executing `setup.py`.
- Try it first in a container, VM, or fresh throwaway directory with no secrets, no cloud credentials and no SSH keys in the environment.
- Never install as root/sudo. Use a dedicated low-privilege user or devcontainer.
- Run the ecosystem audit after install (`npm audit`, `pip-audit`, `cargo audit`) and enable dependency alerts in the repo.
