# Session excerpts

Initial prompt included https://github.com/ajackus/haven-infra-assessment.git and the assessment document.

Assistant excerpt

> I haven't opened or cloned it yet, so you can start recording first.

User

> recording started and you can use wsl ubuntu 24 and it have docker and kubernetes setup as well

Assistant

> Before B1, here's the key point for your narration. A report identifies a tenant, so the access check must follow the tenant to the property and compare its landlord account with the manager's. The same account owns the bill, so an existing tenant_id tag alone fails the cost check.

Assistant verification excerpt

> The pod is 1/1 Running with zero restarts. A request through the Service returned max_upload_mb of 25 and region us-east-1.

## B0 follow-up during live verification

Candidate terminal output

> curl: (52) Empty reply from server

Assistant

> Use the same port that passed our earlier verification.

Candidate terminal output excerpt

> IPv4: dial tcp4 127.0.0.1:8080: connect: connection refused

Assistant

> Changing the local forwarding port alone won't resolve this. We need to inspect the application and pod state.

The candidate supplied pod events showing three liveness timeouts and a container restart. The request failed at the time of that restart. The events did not establish why the HTTP server stopped responding. See [B0](../B0.md) for the timeout change and its limitations.

### Candidate correction - probe timeouts

Candidate account, edited for clarity

I used OpenAI to help deploy and validate the service. The first AI-assisted fix corrected the probe paths but left both probes at the default one-second timeout. The initial request succeeded. During further testing, I saw the port-forward fail and noticed probe timeouts in the pod events. Kubernetes had restarted the container after three consecutive liveness failures.

I corrected the deployment by setting `timeoutSeconds: 3` on both probes. I kept the five-second interval and the failure threshold of three. I checked the new pod's probe settings and confirmed that a request through the Service returned the expected configuration. The longer timeout allows more time for a response. We did not establish what caused the delay.

## B1 review

Candidate

> then how people willknow about I completed B1 and findings?

Assistant excerpt

> Reviewers can currently verify B1 through your implementation, tests, Git history, and DESIGN_NOTES.md. However, they would need to inspect multiple files to understand your findings.

Candidate

> add b1

Assistant excerpt

> Added B1.md and linked it from README.md.

The [B1 report](../B1.md) includes the two-manager access matrix, three failing addresses and a check using an edited plan copy.

## B2 review

Candidate

> cool, we can jump to b2

Assistant excerpt

> B2 verification is complete. I also recommend adding B2.md, following the same documentation approach as B1.

Candidate

> Add b2.md

Assistant excerpt

> Validation: MCP integration test passed.

The [B2 report](../B2.md) distinguishes the automated stdio test from the additional temporary-file checks.
