# Security Hub to SNS End-to-End Notification Test

Date: 2026-11-30
Region: us-east-1
Result: PASSED

## Architecture
Security Hub -> EventBridge -> SNS -> Email

## Finding
- Title: SSM documents should have the block public sharing setting enabled
- Severity: CRITICAL
- Workflow: NEW
- Record state: ACTIVE
- Finding ID: 2a04928a-59f2-4b9e-a5cf-9f5544eca9cb

## EventBridge
- Rule: secure-platform-securityhub-high-severity
- Event ID: ced27386-4887-7ef8-182d-47499ff2f6e5
- Event source: aws.securityhub
- Event type: Security Hub Findings - Imported
- MatchedEvents: 1
- Invocations: 1
- FailedInvocations: No datapoint returned

## SNS
- Topic: secure-platform-security-incidents
- NumberOfMessagesPublished: 1
- NumberOfNotificationsDelivered: 1
- NumberOfNotificationsFailed: 0

## Email verification
An AWS Notifications email was received containing the actual Security Hub finding event.

## Conclusion
The Security Hub -> EventBridge -> SNS -> Email notification workflow
was successfully tested end to end.
