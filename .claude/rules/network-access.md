<!-- Synced from jlnerd/Portfolio:.claude/rules/network-access.md by the rule-sync skill. Edit it there: the next sync overwrites changes made here. -->

# Unblock Network Access Instead of Reporting "Could Not Verify"

This rule applies in every one of John's repositories. Cloud sessions run with a limited network allowlist. When a source you need is unreachable because of that allowlist, fix the access and carry on. Don't report the check as unverifiable, and don't ask John to do it for you.

## Tell a Block From a Real Failure

- **A block**: the proxy refuses the host (an `[agent-proxy]` line, "request blocked", a 403/405/407 from the proxy, or a host that does not resolve). Fix it as below.
- **A real failure**: the site answers with its own 404, 410 or 500. Opening the network won't help. Confirm with `curl -s -o /dev/null -w '%{http_code}' <url>` once the host is allowed, then record that the page doesn't exist or is gone, and look for the same content at another URL (site search, footer links, the Wayback Machine if it is allowed).

## How to Unblock

1. In Claude Code, read `read_documentation` topic `environment.network` for the current steps.
2. In Claude Code, call `get_environment`, then `update_environment` with `add_allowed_hosts`: exact hostnames only, the smallest set the task needs, and say in one sentence what the hosts are for. John approves every change. If the session's environment is the shared Default and the need is specific to one repository, prefer `create_environment` with `switch_session: "network_only"`. In Antigravity, use connected plugins/tools or ask John to allow the host or connect the required plugin.
3. Public GitHub repositories need no allowlist change: attach them with `add_repo` in Claude Code (read access is served by the git proxy) and clone shallow; in Antigravity, use `gh api` or a mounted clone.
4. Retry once after about 30 seconds if the host is still blocked. If John declines, say what stays unverified and why.

## Record It

Say in the issue comment or pull request which hosts you added, so John can remove them later. Never put credentials in environment variables or scripts to get around a block; use `request_credential` in Claude Code or a credential card in Antigravity.
