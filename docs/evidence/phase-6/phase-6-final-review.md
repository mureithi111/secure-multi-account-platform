# Phase 6 — Encryption: Final Review

**Project:** Secure, Automated, Multi-Account Cloud Platform  
**Region:** us-east-1  
**Status:** PASS WITH DOCUMENTED LIMITATIONS  
**Completion date:** 1 December 2026

## 1. Customer-Managed KMS Key

Created a dedicated customer-managed symmetric KMS key:

- Alias: `alias/secure-platform-encryption`
- Key ID: `9c691184-c032-4d1c-b9ef-6578dab84f96`
- Key state: Enabled
- Key usage: ENCRYPT_DECRYPT
- Automatic rotation: Enabled
- Rotation period: 365 days
- Next scheduled rotation: 1 December 2027

## 2. CloudWatch Logs Encryption

Associated the customer-managed KMS key with:

- `/aws/lambda/SecurePlatformIncidentHandler`
- `aws-waf-logs-secure-platform-app`

The KMS key policy includes the CloudWatch Logs service principal and encryption-context restrictions for these log groups.

## 3. S3 Encryption

Verified default encryption on the project buckets:

- `secure-multi-account-platform-deploy-345549356290-us-east-1`
- `secure-multi-account-platform-incidents-345549356290-us-east-1`

Both use SSE-S3 (AES256), with SSE-C blocked.

The existing encryption configuration was retained to avoid unnecessary IAM changes or disruption to deployment and incident-response workflows.

## 4. EBS Encryption

Verified that both project-related EBS volumes are encrypted:

- `vol-074b482403257f5de`
- `vol-09f4d03a5a45150dd`

Both use the AWS-managed EBS KMS key.

## 5. Application Secrets

No application-specific secret currently exists for this capstone application. No dummy secret was created.

The unrelated Commerce secret was left unchanged.

## 6. ACM Certificate and HTTPS

A self-signed RSA-2048 certificate was generated for:

`secure-platform-app-alb-1364684500.us-east-1.elb.amazonaws.com`

The private key is stored outside the project directory at:

`~/.secure-platform-certs/secure-platform-alb.key`

Its permissions are restricted to owner read/write (600). The private key was not copied into the repository or evidence directory.

The public certificate was imported into ACM:

- Certificate ARN: `arn:aws:acm:us-east-1:345549356290:certificate/ee5a39ff-8e88-4fbd-aa93-88638cbba862`
- Status: ISSUED
- Type: IMPORTED
- Expiry: 1 December 2027
- Renewal eligibility: INELIGIBLE

### ALB Listener Configuration

- HTTP port 80: HTTP 301 redirect to HTTPS port 443.
- HTTPS port 443: forwards to `SecurePlatform-App-TG`.
- TLS policy: `ELBSecurityPolicy-TLS13-1-2-2021-06`.
- Supported protocols: TLS 1.2 and TLS 1.3.
- ALB security group permits inbound TCP 443.

### HTTPS and Redirect Tests

| Test | Observed result | Status |
|---|---|---|
| HTTPS application request | HTTP 200 | PASS |
| HTTP request | HTTP 301 | PASS |
| HTTP redirect destination | HTTPS port 443 | PASS |
| TLS 1.2 request | HTTP 200 | PASS |
| TLS 1.3 request | HTTP 200 | PASS |

The HTTPS tests used curl's `-k` option because the certificate is self-signed.

## 7. Documented Limitations

1. The certificate is self-signed and is not publicly trusted by browsers or operating systems. Clients will display certificate trust warnings unless they explicitly trust this certificate.
2. Imported certificates are not automatically renewed by ACM. The certificate expires on 1 December 2027 and must be replaced before expiry.
3. The S3 deployment and incident buckets use SSE-S3 rather than the dedicated customer-managed KMS key.
4. EBS volumes are encrypted using the AWS-managed EBS key rather than the dedicated customer-managed key.
5. No application-specific secret currently exists to demonstrate customer-managed encryption in Secrets Manager.
6. The dedicated customer-managed KMS key may incur ongoing key-storage and API request charges.

## 8. Evidence Inventory

Important evidence files are stored in `docs/evidence/phase-6/`, including:

- `kms-key-created.json`
- `kms-key-verified.json`
- `kms-rotation-verified.json`
- `kms-cloudwatch-logs-policy.json`
- `cloudwatch-kms-associations.json`
- `deployment-bucket-encryption.json`
- `incidents-bucket-encryption.json`
- `ebs-encryption-verified.json`
- `acm-self-signed-import.json`
- `acm-self-signed-description.json`
- `acm-final-verification.json`
- `alb-https-listener.json`
- `alb-http-redirect-listener.json`
- `alb-https-tls-policy.json`
- `alb-final-listeners.json`
- `tls-1-2-test.txt`
- `tls-1-3-test.txt`

The private key is intentionally excluded from project evidence.

## 9. Final Assessment

The dedicated KMS key, automatic rotation, CloudWatch Logs encryption, existing S3/EBS encryption, ACM certificate import, HTTPS listener, HTTP-to-HTTPS redirect, and TLS 1.2/1.3 connectivity tests have been completed.

**Phase 6 is closed with documented limitations.**
