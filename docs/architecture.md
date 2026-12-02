# Secure, Automated, Multi-Account Cloud Platform

**AWS Region:** us-east-1  
**Date:** 1 December 2026

## 1. AWS Organization

- Management account: organization management and deployed workloads.
- Security account: centralized CloudTrail S3 archive.
- Security OU: contains the Security account.
- Production OU: SCP attached; no member account.
- Development OU: created; no member account.

The Production SCP denies EC2 instance termination and stopping
CloudTrail logging. Enforcement against a Production member account
was not tested because the OU has no member accounts.

## 2. Architecture Diagram

### GitHub Deployment
GitHub Actions
    |
    v
GitHub OIDC Provider
    |
    v
DevOpsEngineer IAM Role
    |
    v
S3 Deployment Bucket

### Security Incident Response
GuardDuty / Security Hub
    |
    v
EventBridge
    |
    v
Step Functions
    |
    v
Incident Lambda
    |------> S3 Incident Evidence
    |------> SNS Notifications
    |------> Systems Manager

### Application Security
Internet Users
    |
    v
Application Load Balancer
    |
    v
AWS WAF
    |
    v
EC2 Sample Application

### Centralized Monitoring
AWS Config / GuardDuty / Lambda / WAF
    |
    v
CloudWatch Logs

### Organization Logging
AWS Organization CloudTrail
    |
    v
Security Account S3 Archive

## 3. Identity and Deployment

GitHub Actions authenticates to AWS through the GitHub OIDC
provider and assumes the DevOpsEngineer IAM role.

The role trust policy restricts access to the configured
GitHub repository and main branch.

A permission boundary denies destructive S3 bucket and
object deletion actions. A scoped deployment policy permits
the workflow to upload deployment content to the designated
S3 bucket.

A successful GitHub Actions deployment was verified.

An unauthorized-branch rejection test has not been performed.
This remains an outstanding validation item.

## 4. Security Event Detection and Incident Response

The incident response workflow is:

1. GuardDuty generates a security finding.
2. EventBridge evaluates the finding and its severity.
3. Matching high-severity events start Step Functions.
4. Step Functions invokes the incident Lambda handler.
5. Lambda archives incident evidence in S3.
6. Lambda publishes an SNS notification.

A synthetic test successfully exercised this workflow.

A separate synthetic EC2 test applied an isolation marker
using instance tags. This does not block network traffic
and is not network-level quarantine.

## 5. Compliance and Security Hub

AWS Config records S3 bucket configuration and evaluates the
managed S3 server-side encryption rule.

Automatic remediation is configured using the
AWS-EnableS3BucketEncryption Systems Manager document.

All evaluated buckets were compliant during validation.
Therefore, actual remediation execution was not demonstrated.

Security Hub uses the AWS Foundational Security Best Practices
standard. Its high-severity EventBridge-to-SNS notification
integration was tested successfully.

## 6. Application Security

The sample EC2 application runs behind an Application
Load Balancer and AWS WAF.

HTTP requests redirect to HTTPS.

WAF uses:
- AWS Managed Common Rule Set.
- AWS Managed SQLi Rule Set.
- A rate-based rule configured for 100 requests per
  five minutes per IP address.

SQL injection and XSS test requests returned HTTP 403.
Their corresponding WAF BLOCK events were confirmed in
CloudWatch Logs.

Rate-limit enforcement was not demonstrated.

The ALB uses an imported self-signed certificate because
no domain was available for public ACM validation.
HTTPS works, but browsers do not publicly trust the certificate.

## 7. Encryption and Centralized Logging

- Customer-managed KMS key with automatic rotation enabled.
- Selected CloudWatch log groups associated with the KMS key.
- S3 deployment and incident buckets use SSE-S3.
- EBS volumes use AWS-managed EBS encryption.
- The ALB supports TLS 1.2 and TLS 1.3.
- Organization CloudTrail delivers audit logs to an S3
  archive in the Security account.

## 8. Implementation Limitations

1. Production and Development OUs have no member accounts.
2. Production SCP enforcement against a member account
   was not tested.
3. Actual AWS Config remediation execution was not demonstrated.
4. EC2 network-level quarantine was not implemented.
5. Unauthorized GitHub branch rejection was not tested.
6. WAF rate-limit enforcement was not demonstrated.
7. The self-signed certificate is not publicly trusted.
8. Some AWS services and enabled GuardDuty features may
   incur ongoing charges.

## 9. Conclusion

The platform demonstrates organizational guardrails,
federated GitHub deployment, threat detection, incident
workflow execution, S3 evidence archival, SNS notifications,
compliance monitoring, WAF protection, centralized logging
and encryption.

The limitations above remain part of the final implementation
record and must not be presented as completed controls.
