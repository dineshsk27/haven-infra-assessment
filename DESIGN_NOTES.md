# Design notes

The assignment labels the policies B1 and MCP B2. The starter files call these B2 and B3.

## Cost check and idempotency

The exact idempotency key for a finding is resource_changes[i].address within one plan invocation. A local set records each failing address once. Sorting it makes the CLI and MCP output deterministic. There is no persistent checked-plan key. Each run reads the current input from scratch, so replacing a plan at the same path cannot reuse stale findings.

A tags key indicates taggability even when null. Presence of tags_all takes precedence even when empty, so provider defaults count and a null effective map cannot be masked by a local tag. The CLI returns 0 for clean plans, 1 for findings and 2 for unreadable or invalid plan data detected during evaluation. It does not validate the complete Terraform schema.

## MCP transport and trust boundary

Run python -m mcp_server from the checkout. The official Python SDK uses stdio so a local client can launch a subprocess without a listening network port. The sole tool check_plan accepts plan_path, for example plan.json, and returns a list of failing addresses. An empty list indicates success.

The server defaults to fixtures. Set HAVEN_PLAN_DIR at launch for another dedicated directory. Tool callers control both the requested path and potentially the plan contents. The server resolves symlinks, requires a regular .json file inside the configured directory, reads at most 10 MiB plus one overflow byte and returns a generic error on rejected input. Addresses are untrusted data. Neither adapter runs Terraform or calls AWS.

The process retains its OS user's permissions. Use a read-only directory controlled by the operator because path checks alone cannot prevent a concurrent file swap. Plans can contain secrets, so the tool returns only addresses.

## Report authorization

The API assumes trusted actor and report records. It follows current ownership and denies ambiguous links even if the first matching record would grant access. Linear scans suit the supplied lists. A production datastore should enforce uniqueness and perform the ownership join against a consistent snapshot.
