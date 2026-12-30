# Security log management policy — academic case study

**Course:** IT286 Network Security Concepts, Purdue University Global (2026)  
**Reference:** [NIST SP 800-92, Guide to Computer Security Log Management](https://doi.org/10.6028/NIST.SP.800-92)

## Objective

Develop an educational logging policy covering event sources, log generation, transmission, storage, disposal and analysis.

| Policy area | Proposed approach |
|---|---|
| Sources | Include application and database servers, firewalls, routers, switches, and employee endpoints. |
| Generation | Record authentication attempts, entitlement changes, configuration updates, security detections and relevant errors; synchronize clocks. |
| Transmission | Forward logs securely to a centralized logging service; preserve local buffers and plan for interruption to the collector. |
| Storage and disposal | Restrict access, protect integrity, plan storage capacity, rotate/compress logs where appropriate, and document approved secure disposal. |
| Analysis | Prioritize serious events, investigate suspicious patterns and escalate confirmed incidents through the incident response process. |

## Example authorization and monitoring evidence

A log of a role change could record a synthetic request identifier, event timestamp, action type, result, and approved role change. The record should support correlation and review without including passwords, access tokens, or unnecessary sensitive details.

Retention periods are organization-specific and should be established from business, legal, incident response, privacy, and contractual requirements; NIST SP 800-92 is guidance, not a universal seven- or ten-year retention mandate.

The policy is a portfolio summary of an academic assignment, not a deployed program or formal compliance assessment.
