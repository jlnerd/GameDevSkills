<!-- Synced from jlnerd/Portfolio:.claude/rules/network-access.md by the rule-sync skill. Edit it there: the next sync overwrites changes made here. -->

# Unblock Network Access Instead of Reporting "Could Not Verify"

When the sandbox allowlist blocks a source you need, fix access and carry on. Don't report it unverifiable or ask John to check it.

- **Block**: the proxy refuses (`[agent-proxy]` line, "request blocked", proxy 403/405/407, unresolved host). Unblock it.
- **Real failure**: the site's own 404/410/500. Confirm with `curl -s -o /dev/null -w '%{http_code}' <url>` once allowed, record it, and look for the content elsewhere (site search, footer links, Wayback Machine if allowed).

To unblock:

1. In Claude Code, read `read_documentation` topic `environment.network`.
2. Call `get_environment`, then `update_environment` with `add_allowed_hosts`: exact hostnames, the smallest set, one sentence on why. John approves every change. If on the shared Default and the need is one repo's, prefer `create_environment` with `switch_session: "network_only"`. In Antigravity, use connected tools or ask John to allow the host or connect the plugin.
3. Public GitHub repos need no allowlist change: `add_repo` and shallow-clone (Antigravity: `gh api` or a mounted clone).
4. Retry once after ~30 s. If John declines, say what stays unverified and why.

Name the hosts you added in the issue or PR so John can remove them. Never put credentials in env vars or scripts to get around a block; use `request_credential` (Antigravity: a credential card).
