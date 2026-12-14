# Security Policy

## Supported versions

Only the latest release on [PyPI](https://pypi.org/project/nativeprompt/) receives fixes.

## Reporting a vulnerability

Please report vulnerabilities privately through GitHub: open the **Security** tab of this
repository and click **Report a vulnerability**. Do not open a public issue.

I aim to reply within 7 days and to ship the fix in the next release.

## Scope

nativeprompt has zero runtime dependencies and works offline. The only network access is the
`nativeprompt update` command, which you run yourself. It downloads public vendor documentation
pages and compares them with the saved snapshots.

The prompt you pass to nativeprompt is data, not a command. It goes in through stdin and is
never put on a command line. If you find a way to make a prompt run as a command, please report it.
