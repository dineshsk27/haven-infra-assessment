# Product questions before implementation

| Question | Working assumption |
|---|---|
| Who establishes the manager's identity and scope? | The caller supplies an authenticated manager and authoritative records. Deny other actor types. |
| Does a manager cover every property in the account? | Yes, including properties without a separate manager assignment. |
| Which account controls historical reports after a move? | Use the current tenant and property links. Deny missing or ambiguous links. |
| Should a tag be validated against an account registry? | Require a nonblank string only. No external lookup. |
| Should findings persist between builds? | Return a complete, deduplicated list per invocation. CI owns report storage. |
