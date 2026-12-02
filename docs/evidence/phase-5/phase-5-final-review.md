# Phase 5 — Application Security: Final Review

**Project:** Secure, Automated, Multi-Account Cloud Platform  
**Phase:** 5 — Application Security  
**Region:** us-east-1  
**Review date:** 1 December 2026  
**Status:** Core implementation and validation complete; rate-limit enforcement limitation documented.

## 1. Implementation Summary

A sample web application was deployed on a dedicated Amazon EC2 instance running Amazon Linux 2023. Nginx serves the application landing page.

The application is exposed through an internet-facing Application Load Balancer (ALB). The EC2 instance security group permits inbound HTTP traffic only from the ALB security group. No SSH ingress rule was configured.

AWS WAF was associated with the ALB to provide application-layer protection and request logging.

## 2. Infrastructure Components

- EC2 application instance: `i-0f02524ce4e9e9453`
- Application security group: `sg-08953dc46889dffad`
- ALB security group: `sg-052d0bdcc1e3368b7`
- Application Load Balancer: `secure-platform-app-alb`
- Target group: `SecurePlatform-App-TG`
- Web ACL: `SecurePlatformAppWebACL`
- WAF log group: `aws-waf-logs-secure-platform-app`

The application instance uses an IAM instance profile with `AmazonSSMManagedInstanceCore`. Instance access and administration use Systems Manager rather than inbound SSH.

## 3. WAF Configuration

The Web ACL contains three rules:

1. AWS Managed Common Rule Set.
2. AWS Managed SQLi Rule Set.
3. Rate-based rule named `RateLimit100RequestsPer5Minutes`, configured for 100 requests over a five-minute evaluation window, aggregated by source IP, with Block action.

WAF logging is configured to deliver events to the CloudWatch log group with seven-day retention.

## 4. Validation Results

| Test | Result | Evidence |
|---|---|---|
| Nginx application deployment | PASS | `application-health-check.json` |
| Application root endpoint | PASS — HTTP 200 | `application-health-check.json` |
| ALB target health | PASS — Healthy | `target-health-final.json` |
| ALB application access | PASS — HTTP 200 | ALB validation evidence |
| SQL injection protection | PASS — HTTP 403 | `waf-log-review.json` and `waf-rate-limit-final-logs.json` |
| XSS protection | PASS — HTTP 403 | WAF log evidence |
| WAF log delivery | PASS | `waf-404-test-confirmed.log` and WAF log reviews |
| Application 404 handling | PASS — HTTP 404 | `waf-404-test-confirmed.log` |
| Rate-limit configuration | PASS — configuration verified | `waf-web-acl-full.json` |
| Rate-limit enforcement | NOT CONFIRMED | Rate-limit test evidence |

## 5. Rate-Limit Test Limitation

Multiple traffic tests were performed, including sequential and concurrent requests. The requests returned HTTP 200, and the reviewed WAF logs did not show a request terminated by `RateLimit100RequestsPer5Minutes`.

AWS WAF's rate-based managed-keys API listed the test client IP, and WAF logs showed the rate-based rule evaluation metadata. However, neither observation proves that a request was blocked.

Therefore, rate-limit configuration is verified, but successful rate-limit enforcement is **not confirmed**. No claim of a successful rate-limit blocking test is made.

## 6. Evidence and Screenshots

Screenshots are stored in `screenshots/phase-5/`:

- `alb-overview.png`
- `alb-healthy-target.png`
- `waf-web-acl-rules.png`
- `waf-blocked-requests.png`

Additional configuration and test evidence is stored in `docs/evidence/phase-5/`, including WAF configuration, SQLi/XSS and rate-limit test logs, and the confirmed 404 WAF log event.

## 7. Cost and Security Considerations

The EC2 instance, its EBS volume, the Application Load Balancer, WAF requests, and CloudWatch log ingestion/storage may incur AWS charges.

The application instance has a public IPv4 address to support outbound Systems Manager connectivity because no NAT gateway was deployed. Inbound application access is restricted to traffic arriving through the ALB security group.

The separate Phase 3 EC2 isolation-test instance was not repurposed or modified as part of this phase.

## 8. Final Assessment

Phase 5's core application deployment, ALB integration, WAF managed-rule configuration, SQLi/XSS blocking, and WAF logging have been implemented and supported by evidence.

The rate-limit rule is configured but its enforcement was not conclusively demonstrated.

**Phase 5 is closed with this documented limitation.**
