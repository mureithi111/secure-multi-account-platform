# Secure, Automated, Multi-Account Cloud Platform

An AWS security capstone demonstrating organizational
guardrails, identity federation, automated incident response,
compliance monitoring, application security and encryption.

**AWS Region:** us-east-1  
**Project status:** Completed with documented limitations

## Project Overview

This project implements a security-focused AWS platform
using preventive, detective and responsive security controls.

### Main Capabilities

- AWS Organizations and Service Control Policies.
- Centralized multi-region AWS CloudTrail logging.
- IAM permission boundaries and GitHub OIDC federation.
- GuardDuty threat detection and EventBridge event routing.
- Step Functions and Lambda incident orchestration.
- S3 incident evidence archival and SNS notifications.
- AWS Config compliance monitoring and remediation configuration.
- Security Hub with AWS Foundational Security Best Practices.
- Application Load Balancer and AWS WAF protection.
- KMS encryption and HTTPS using a self-signed certificate.

## Architecture and Documentation

- [Architecture Document](docs/architecture.md)
- [Final Project Report](docs/final-project-report.md)
- [Implementation Evidence](docs/evidence/)

---

![AWS Organizations foundation](/Secure%20Multi-Account%20AWS%20Architecture.png)

---

## Project Structure

- `.github/workflows/` — GitHub Actions deployment workflow.
- `deployment/` — Application deployment artifact.
- `policies/` — IAM, OIDC and SCP policy documents.
- `docs/` — Architecture, final report and phase evidence.
- `screenshots/` — AWS console and validation screenshots.

## Implementation Phases

| Phase | Description | Result |
|---|---|---|
| 1 | Multi-account foundation | Complete with limitations |
| 2 | IAM and Zero Trust deployment | Functionally complete |
| 3 | Automated incident response | Complete with limitations |
| 4 | Compliance and Security Hub | Complete with limitations |
| 5 | Application security and WAF | Complete with limitations |
| 6 | Encryption and HTTPS | Complete with limitations |
| 7 | Integration validation | Complete with limitations |
| 8 | Final documentation and reporting | Complete with limitations |

## Important Implementation Limitations

The following items were not fully demonstrated:

1. Production SCP enforcement against a member account.
2. Unauthorized GitHub branch rejection.
3. Actual AWS Config remediation execution.
4. Network-level EC2 quarantine.
5. WAF rate-limit enforcement.
6. Public browser trust and managed renewal of the
   self-signed HTTPS certificate.

These limitations are documented in the final report.
The project should not be considered production-ready
without addressing the outstanding items.

## Evidence

The `docs/evidence/` directory contains phase-specific
CLI outputs, validation records and review documents.

The `screenshots/` directory contains visual evidence
from the AWS console and application security tests.

## Screenshot Gallery

### Phase 1 — Multi-Account Foundation

![AWS Organizations foundation](screenshots/phase-1/phase-1.png)

### Phase 2 — IAM and Zero Trust

![GitHub Actions OIDC deployment](screenshots/phase-2/github-actions-oidc-deployment-success.png)

![GitHub Actions OIDC deployment - 1](screenshots/phase-2/github-actions-oidc-deployment-success-1.png)

![GitHub Actions OIDC deployment - 2](screenshots/phase-2/github-actions-oidc-deployment-success-2.png)

![Permission boundary blocked actions](screenshots/phase-2/permission-boundary-blocked-actions.png)

![Permission boundary blocked actions - 1](screenshots/phase-2/permission-boundary-blocked-actions-1.png)

![Permission boundary blocked actions - 2](screenshots/phase-2/permission-boundary-blocked-actions-2.png)

### Phase 3 — Automated Incident Response

![EC2 isolation evidence](screenshots/phase-3/ec2-isolation-evidence.png)

![EC2 isolation evidence - 1](screenshots/phase-3/ec2-isolation-evidence-1.png)

![EventBridge GuardDuty rule](screenshots/phase-3/eventbridge-guardduty-rule.png)

![SNS high-severity notification](screenshots/phase-3/sns-high-severity-notification.png)

![SNS high-severity notification - 1](screenshots/phase-3/sns-high-severity-notification-1.png)

![SNS high-severity notification - 2](screenshots/phase-3/sns-high-severity-notification-2.png)

![Step Functions GuardDuty execution](screenshots/phase-3/stepfunctions-guardduty-execution.png)

![Step Functions GuardDuty execution - 1](screenshots/phase-3/stepfunctions-guardduty-execution-1.png)

### Phase 4 — Compliance and Security Hub

![Config auto-remediation](screenshots/phase-4/config-auto-remediation.png)

![Config dashboard](screenshots/phase-4/config-dashboard.png)

![Security Hub high-severity findings](screenshots/phase-4/securityhub-high-severity-findings.png)

![Security Hub SNS alert email](screenshots/phase-4/securityhub-sns-alert-email.png)

### Phase 5 — Application Security and WAF

![Application Load Balancer healthy target](screenshots/phase-5/alb-healthy-target.png)

![Application Load Balancer overview](screenshots/phase-5/alb-overview.png)

![WAF blocked requests](screenshots/phase-5/waf-blocked-requests.png)

![WAF Web ACL rules](screenshots/phase-5/waf-web-acl-rules.png)

### Phase 6 — Encryption and HTTPS

![Application Load Balancer HTTPS listener](screenshots/phase-6/alb-https-listener-screenshot.png)

![Browser certificate validation](screenshots/phase-6/browser-certificate-validation.png)

### Phase 7 — Integration Validation

![AWS Config compliance](screenshots/phase-7/config-compliance.png)

![GuardDuty findings](screenshots/phase-7/guardduty-findings.png)

![Step Functions execution](screenshots/phase-7/stepfunctions-execution.png)

![GitHub OIDC deployment](screenshots/phase-7/github-oidc-deployment.png)

![GitHub OIDC deployment additional view](screenshots/phase-7/github-oidc-deployment-1.png)


## Final Notes

This repository contains the implementation documentation,
validation evidence and screenshots for the capstone project.

The architecture and final report explain the implemented
controls, test results and outstanding limitations.

All screenshot references use repository-relative paths.

