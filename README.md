# Gino Dinnocente | IT and security project portfolio

Selected academic work and practice demonstrations from my Information Technology studies at Purdue University Global. The portfolio focuses on identity and access management (IAM), governance, risk and compliance (GRC), and security-oriented IT operations.

These are portfolio summaries and AI-assisted, sanitized adaptations of coursework completed in 2026, not wholesale copies of graded submissions. The CareConnectLite work was a team academic project; this portfolio represents my individual Business Analyst, staff-dashboard and test-planning contributions rather than the entire team's code. All demonstrations use fictional data. Nothing here connects to a live system or contains employer or real patient information.

## Selected projects

| Project | Course | Skills |
|---|---|---|
| [CareConnectLite: healthcare application prototype](careconnectlite.md) · [Dashboard demo](careconnectlite-demo.html) | IT299 IT Integrative Project | Requirements, staff dashboard, HTML/JavaScript, role-based access testing |
| [Identity governance and access reviews](identity-governance.md) · [Python demo](access_review.py) | MM250 Discrete Mathematics | Set theory, access-control matrices, entitlement reconciliation, least privilege |
| [Information security risk assessment](risk-assessment.md) | IT286 Network Security Concepts | NIST SP 800-30, threats, vulnerabilities, risk treatment |
| [Security log management policy](logging-policy.md) | IT286 Network Security Concepts | NIST SP 800-92, auditability, log collection, retention and analysis |
| [Website security recommendations](website-security.md) | IT286 Network Security Concepts | NIST SP 800-53 Rev. 5, RBAC, MFA, security controls, remediation |
| [Python operations examples](python-examples.md) · [Error logging](error_logging.py) · [License inventory](license_inventory.py) | IN254 Python | Exception handling, validation, CSV processing and reporting |

## Run the demonstrations

Open `careconnectlite-demo.html` in a browser to explore the simulated dashboard and role selector. This is a UI-only simulation, not real authentication or authorization.

For the Python examples, use Python 3.10 or later. No third-party packages are required:

```bash
python access_review.py
python error_logging.py
python license_inventory.py
```

The latter two scripts use temporary files and clean up automatically. The access review produces recommendations for human review; it never changes permissions.

## About the work

- CareConnectLite: an academic team prototype, with individual work documented in the project case study.
- NIST case studies: academic policy and security recommendations, not claims of formal compliance certification or real-world audit execution.
- Code demonstrations: AI-assisted adaptations of coursework concepts, with synthetic inputs and explicit limitations.

