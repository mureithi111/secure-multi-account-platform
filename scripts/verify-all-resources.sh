#!/usr/bin/env bash

REGION="us-east-1"
OUT="docs/evidence/aws-resource-inventory.txt"

exec > >(tee "$OUT") 2>&1

echo "=================================================="
echo "SECURE MULTI-ACCOUNT PLATFORM — AWS RESOURCE AUDIT"
echo "Date: $(date -Is)"
echo "Region: $REGION"
echo "=================================================="

run() {
  echo
  echo "========== $1 =========="
  shift
  "$@" --region "$REGION" --output json 2>&1
}

echo
echo "========== AWS ACCOUNT =========="
aws sts get-caller-identity --output json

run "ORGANIZATIONS ROOTS" aws organizations list-roots
run "ORGANIZATIONS ACCOUNTS" aws organizations list-accounts
run "ORGANIZATIONAL UNITS" aws organizations list-ous \
  --parent-id r-ye7q
run "SERVICE CONTROL POLICIES" aws organizations list-policies \
  --filter SERVICE_CONTROL_POLICY
run "PRODUCTION SCP" aws organizations describe-policy \
  --policy-id p-e1zcmt2t

run "CLOUDTRAIL TRAILS" aws cloudtrail describe-trails
run "CLOUDTRAIL STATUS" aws cloudtrail get-trail-status \
  --name organization-cloudtrail

run "IAM PROJECT ROLES" aws iam list-roles \
  --query "Roles[?contains(RoleName, 'SecurePlatform') || RoleName=='DevOpsEngineer']"
run "IAM PROJECT POLICIES" aws iam list-policies \
  --scope Local \
  --query "Policies[?contains(PolicyName, 'SecurePlatform') || contains(PolicyName, 'DevOps') || PolicyName=='ProductionSecurityGuardrails']"
run "GITHUB OIDC PROVIDERS" aws iam list-open-id-connect-providers

run "S3 BUCKETS" aws s3api list-buckets

for bucket in \
  secure-multi-account-platform-deploy-345549356290-us-east-1 \
  secure-multi-account-platform-incidents-345549356290-us-east-1 \
  secure-multi-account-cloudtrail-277731208475 \
  event-driven-auto-remediation-config-345549356290-us-east-1
do
  echo
  echo "========== S3 BUCKET: $bucket =========="
  aws s3api get-bucket-location --bucket "$bucket" 2>&1
  aws s3api get-bucket-encryption --bucket "$bucket" 2>&1
  aws s3api get-public-access-block --bucket "$bucket" 2>&1
done

run "EC2 INSTANCES" aws ec2 describe-instances
run "EBS VOLUMES" aws ec2 describe-volumes
run "EC2 SECURITY GROUPS" aws ec2 describe-security-groups
run "APPLICATION LOAD BALANCERS" aws elbv2 describe-load-balancers
run "TARGET GROUPS" aws elbv2 describe-target-groups
run "ACM CERTIFICATES" aws acm list-certificates

run "WAF WEB ACLS" aws wafv2 list-web-acls --scope REGIONAL

run "GUARDDUTY DETECTORS" aws guardduty list-detectors

for detector in $(aws guardduty list-detectors \
  --region "$REGION" --query 'DetectorIds[]' --output text 2>/dev/null)
do
  run "GUARDDUTY DETECTOR $detector" aws guardduty get-detector \
    --detector-id "$detector"
done

run "EVENTBRIDGE RULES" aws events list-rules
run "LAMBDA FUNCTIONS" aws lambda list-functions
run "STEP FUNCTIONS STATE MACHINES" aws stepfunctions list-state-machines
run "SNS TOPICS" aws sns list-topics

run "CONFIG RECORDERS" aws configservice describe-configuration-recorders
run "CONFIG RECORDER STATUS" aws configservice describe-configuration-recorder-status
run "CONFIG RULES" aws configservice describe-config-rules
run "CONFIG REMEDIATION CONFIGURATIONS" aws configservice describe-remediation-configurations

run "SECURITY HUB STATUS" aws securityhub describe-hub
run "SECURITY HUB ENABLED STANDARDS" aws securityhub get-enabled-standards

run "SSM DOCUMENTS" aws ssm list-documents \
  --filters Key=Owner,Values=Self
run "SSM MANAGED INSTANCES" aws ssm describe-instance-information

run "KMS ALIASES" aws kms list-aliases
run "KMS PROJECT KEY" aws kms describe-key \
  --key-id alias/secure-platform-encryption

run "CLOUDWATCH LOG GROUPS" aws logs describe-log-groups

echo
echo "=================================================="
echo "AUDIT FINISHED"
echo "Inventory saved to: $OUT"
echo "Review errors and AccessDenied responses separately."
echo "No AWS resources were modified."
echo "=================================================="
