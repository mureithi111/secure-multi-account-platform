# Secure, Automated, Multi-Account Cloud Platform

## Final Project Report

**AWS Region:** us-east-1  
**Report Date:** 1 December 2026  
**Project Status:** Completed with documented limitations

## 1. Executive Summary

This project implemented and validated a security-focused
AWS cloud platform using organizational guardrails,
centralized audit logging, identity federation, automated
incident workflows, compliance monitoring, application
protection and encryption.

The implementation uses AWS Organizations, IAM, GitHub
OIDC, GuardDuty, EventBridge, Step Functions, Lambda,
Systems Manager, SNS, S3, AWS Config, Security Hub,
Elastic Load Balancing, AWS WAF, CloudWatch and KMS.

The project successfully demonstrated several end-to-end
workflows. Some controls were configured but could not be
fully validated. These limitations are documented rather
than represented as successful tests.

## 2. Project Objectives

The main objectives were to:

- Establish a multi-account organizational foundation.
- Apply preventive controls through Service Control Policies.
- Implement least-privilege access and permission boundaries.
- Deploy through GitHub Actions using OIDC federation.
- Detect security findings and automate incident workflows.
- Monitor resource compliance and configure remediation.
- Protect a sample application using AWS WAF and HTTPS.
- Encrypt selected resources and centralize audit logs.
- Validate integrations and preserve implementation evidence.

## 3. Implementation Summary

### 3.1 Multi-Account Foundation

AWS Organizations All Features was enabled. Security,
Production and Development organizational units were created.
The Security account was placed in the Security OU.

A Production SCP was attached to deny EC2 instance
termination and stopping CloudTrail logging.

An organization CloudTrail was configured for multi-region
logging and delivery to an S3 archive in the Security account.

**Limitation:** Production and Development have no member
accounts. SCP enforcement against a Production member account
was therefore not tested.

### 3.2 Identity and Deployment

A DevOpsEngineer IAM role was created with a permission
boundary denying destructive S3 deletion operations.

GitHub Actions uses the GitHub OIDC provider to assume
this role. Its trust policy restricts access to the
configured repository and main branch.

A successful GitHub Actions deployment uploaded the
application artifact to the designated S3 bucket.
The deployed object was verified.

**Limitation:** Unauthorized-branch rejection was not tested.

### 3.3 Incident Detection and Response

GuardDuty findings are evaluated by EventBridge.
High-severity findings start a Step Functions workflow,
which invokes a Lambda handler.

The handler archives incident evidence in S3 and publishes
notifications through SNS.

A synthetic high-severity GuardDuty event successfully
executed the workflow.

A separate synthetic EC2 test applied an isolation marker
using instance tags.

**Limitation:** The tag-based marker does not block network
traffic. Network-level EC2 quarantine was not implemented.

### 3.4 Compliance and Security Hub

AWS Config was configured to record S3 bucket resources
and evaluate the managed S3 encryption compliance rule.

Automatic remediation was configured using the
AWS-EnableS3BucketEncryption Systems Manager document.

Security Hub was enabled with the AWS Foundational
Security Best Practices standard. GuardDuty and Config
integrations were enabled.

A high-severity Security Hub EventBridge-to-SNS
notification test succeeded. The event was matched,
the target was invoked, and SNS delivered the notification.

**Limitation:** All evaluated buckets were compliant.
No actual AWS Config remediation execution was demonstrated.

### 3.5 Application Security

A sample EC2 application was deployed behind an
Application Load Balancer and AWS WAF.

The WAF configuration includes the AWS Managed Common
Rule Set, SQL injection protections and a rate-based rule.

SQL injection and cross-site scripting test requests
were blocked with HTTP 403 responses. Corresponding
WAF BLOCK events were confirmed in CloudWatch Logs.

HTTP traffic redirects to HTTPS. HTTPS was verified
using TLS 1.2 and TLS 1.3.

**Limitations:** Rate-limit enforcement was not demonstrated.
The imported self-signed certificate works for testing
but is not publicly trusted by browsers.

### 3.6 Encryption and Centralized Logging

A dedicated customer-managed KMS key was created with
automatic annual rotation enabled.

Selected CloudWatch log groups use the customer-managed
key. Deployment and incident S3 buckets use SSE-S3.
EBS volumes use AWS-managed EBS encryption.

The Application Load Balancer supports TLS 1.2 and TLS 1.3.
The HTTP listener redirects requests to HTTPS.

Organization CloudTrail delivers audit logs to the
centralized Security account S3 archive.

**Limitations:** The self-signed certificate is not
publicly trusted and cannot use ACM managed renewal.
No application-specific secret was created for this project.

## 4. Integration Validation

Integration validation reviewed the major security and
deployment workflows without creating additional
infrastructure.

The following results were confirmed:

- AWS Config reported the S3 encryption rule as COMPLIANT.
- The Config remediation configuration was present.
- No Config remediation execution was recorded.
- GuardDuty-to-EventBridge-to-Step Functions execution
  succeeded for a synthetic high-severity finding.
- The separate EC2 tag-based isolation workflow succeeded.
- GitHub Actions completed an OIDC-based deployment.
- The deployed S3 object was verified.
- WAF blocked SQL injection and XSS test requests.
- HTTPS and HTTP-to-HTTPS redirection worked.
- Security Hub high-severity notification delivery succeeded.

The validation results and limitations are preserved
under `docs/evidence/phase-7/`.

## 5. Outstanding Limitations

The following items were not fully demonstrated:

1. Production SCP enforcement against a member account.
2. Rejection of an unauthorized GitHub branch.
3. Actual AWS Config automatic remediation execution.
4. Network-level EC2 isolation.
5. WAF rate-limit enforcement.
6. Public browser trust and managed renewal of the
   self-signed HTTPS certificate.

These are validation or implementation limitations.
They must not be reported as successful controls.

## 6. Conclusion

The project demonstrates a practical AWS security
architecture combining organizational controls,
identity federation, threat detection, incident
orchestration, compliance monitoring, application
protection, encryption and centralized logging.

The successful tests provide evidence that the major
integrations operate as configured. The documented
limitations identify the controls that require further
implementation or validation before production use.

The project is considered completed with documented
limitations. Supporting evidence is retained in the
project's `docs/evidence/` and `screenshots/` directories.

## 7. Exam-Style Questions and Answers

### Question 1: What is the purpose of AWS Organizations SCPs?

**Answer:** Service Control Policies define the maximum
permissions available to accounts in an organization or OU.
They act as guardrails and do not grant permissions by
themselves. In this project, the Production SCP denies
EC2 instance termination and stopping CloudTrail logging.

### Question 2: Why use GitHub OIDC instead of static AWS keys?

**Answer:** OIDC allows GitHub Actions to obtain temporary
AWS credentials through role assumption. This avoids
storing long-lived AWS access keys in GitHub secrets.
A restricted trust policy limits which repository and
branch can assume the deployment role.

### Question 3: How do EventBridge and Step Functions support
automated incident response?

**Answer:** EventBridge matches events against configured
rules and starts the appropriate workflow. Step Functions
orchestrates the response steps, such as invoking Lambda,
archiving evidence and publishing notifications.

### Question 4: What is the difference between AWS Config
detection and remediation?

**Answer:** AWS Config evaluates resource configurations
against compliance rules and identifies non-compliant
resources. Remediation performs corrective actions, often
through Systems Manager Automation. Config detection does
not mean remediation has successfully executed.

### Question 5: Why use AWS WAF in front of an application?

**Answer:** AWS WAF inspects incoming web requests and
applies rules to allow, block or count traffic. Managed
rules can help protect against common web exploits, while
rate-based rules help control excessive request rates.
In this project, SQL injection and XSS test requests
were blocked by WAF.

## 8. Final Assessment

**Overall result:** Completed with documented limitations.

The project demonstrates the configuration and successful
testing of several AWS security integrations. The evidence
and limitations in this report should be considered
together when assessing production readiness.
