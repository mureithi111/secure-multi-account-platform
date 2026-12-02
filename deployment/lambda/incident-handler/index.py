import json
import os
import logging
import boto3
from datetime import datetime, timezone
from uuid import uuid4
from botocore.exceptions import ClientError

logger = logging.getLogger()
logger.setLevel(logging.INFO)

s3 = boto3.client("s3")
sns = boto3.client("sns")
ec2 = boto3.client("ec2")

BUCKET_NAME = os.environ["INCIDENT_BUCKET"]
SNS_TOPIC_ARN = os.environ["SNS_TOPIC_ARN"]

# Strict allowlist: only this dedicated capstone instance is eligible.
ISOLATION_TARGET_INSTANCE_ID = "i-0ab7a887a4c060f82"
EXPECTED_PROJECT = "secure-multi-account-platform"


def isolate_instance(instance_id, finding_id, timestamp):
    """Safely apply isolation evidence tags to the dedicated test instance."""

    if not instance_id:
        return {
            "status": "SKIPPED",
            "reason": "Finding does not identify an EC2 instance"
        }

    if instance_id != ISOLATION_TARGET_INSTANCE_ID:
        return {
            "status": "SKIPPED",
            "reason": "Instance is not the authorized capstone isolation target",
            "instance_id": instance_id
        }

    try:
        response = ec2.describe_instances(InstanceIds=[instance_id])

        instances = [
            instance
            for reservation in response.get("Reservations", [])
            for instance in reservation.get("Instances", [])
        ]

        if len(instances) != 1:
            return {
                "status": "SKIPPED",
                "reason": "Target instance was not found exactly once",
                "instance_id": instance_id
            }

        instance = instances[0]
        existing_tags = {
            tag["Key"]: tag["Value"]
            for tag in instance.get("Tags", [])
        }

        if existing_tags.get("Project") != EXPECTED_PROJECT:
            return {
                "status": "SKIPPED",
                "reason": "Project tag validation failed",
                "instance_id": instance_id
            }

        if existing_tags.get("IsolationEligible") != "true":
            return {
                "status": "SKIPPED",
                "reason": "Isolation eligibility tag validation failed",
                "instance_id": instance_id
            }

        if instance.get("State", {}).get("Name") in [
            "shutting-down",
            "terminated"
        ]:
            return {
                "status": "SKIPPED",
                "reason": "Instance is shutting down or terminated",
                "instance_id": instance_id
            }

        ec2.create_tags(
            Resources=[instance_id],
            Tags=[
                {"Key": "IsolationStatus", "Value": "ISOLATED"},
                {
                    "Key": "IsolationReason",
                    "Value": "GuardDutyHighSeverityFinding"
                },
                {"Key": "IsolationFindingId", "Value": finding_id},
                {"Key": "IsolationTimestamp", "Value": timestamp}
            ]
        )

        logger.info(
            "EC2 isolation tags applied: instance_id=%s finding_id=%s",
            instance_id,
            finding_id
        )

        return {
            "status": "ISOLATED",
            "instance_id": instance_id,
            "method": "Tag-based isolation marker",
            "network_traffic_blocked": False
        }

    except ClientError as error:
        logger.exception("EC2 isolation operation failed")
        return {
            "status": "FAILED",
            "instance_id": instance_id,
            "reason": error.response.get("Error", {}).get(
                "Code", "EC2OperationFailed"
            )
        }


def lambda_handler(event, context):
    logger.info("Received event: %s", json.dumps(event))

    if event.get("source") != "aws.guardduty":
        raise ValueError("Rejected event: source is not GuardDuty")

    if event.get("detail-type") != "GuardDuty Finding":
        raise ValueError("Rejected event: not a GuardDuty Finding")

    finding = event.get("detail", {})

    try:
        severity = float(finding.get("severity", 0))
    except (TypeError, ValueError):
        raise ValueError("Rejected event: invalid finding severity")

    if severity < 7.0:
        logger.info(
            "Finding ignored: severity %.1f is below threshold",
            severity
        )
        return {
            "status": "ignored",
            "reason": "Finding severity is below 7.0",
            "severity": severity
        }

    finding_id = finding.get("id") or str(uuid4())
    now = datetime.now(timezone.utc)
    timestamp = now.isoformat()
    date_path = now.strftime("%Y/%m/%d")

    resource = finding.get("resource", {})
    instance_details = resource.get("instanceDetails", {})
    instance_id = instance_details.get("instanceId")

    isolation = isolate_instance(
        instance_id=instance_id,
        finding_id=finding_id,
        timestamp=timestamp
    )

    object_key = (
        f"guardduty-findings/{date_path}/{finding_id}.json"
    )

    evidence = {
        "event": event,
        "processing": {
            "processed_at": timestamp,
            "isolation": isolation
        }
    }

    s3.put_object(
        Bucket=BUCKET_NAME,
        Key=object_key,
        Body=json.dumps(evidence, indent=2).encode("utf-8"),
        ContentType="application/json"
    )

    title = finding.get("title", "GuardDuty security finding")
    account_id = finding.get("accountId", "unknown")
    region = finding.get("region", "unknown")

    message = (
        "HIGH-SEVERITY GUARDDUTY FINDING\n\n"
        f"Title: {title}\n"
        f"Severity: {severity}\n"
        f"Account: {account_id}\n"
        f"Region: {region}\n"
        f"Finding ID: {finding_id}\n"
        f"EC2 Instance: {instance_id or 'Not identified'}\n"
        f"Isolation Status: {isolation['status']}\n"
        f"Isolation Details: {isolation.get('reason', isolation.get('method', 'N/A'))}\n"
        f"Evidence: s3://{BUCKET_NAME}/{object_key}\n\n"
        "Note: Tag-based isolation is an identification marker. "
        "It does not block network traffic."
    )

    sns.publish(
        TopicArn=SNS_TOPIC_ARN,
        Subject=f"Security Incident: {title}"[:100],
        Message=message
    )

    logger.info(
        "Incident processed: finding_id=%s severity=%s isolation=%s s3_key=%s",
        finding_id,
        severity,
        isolation["status"],
        object_key
    )

    return {
        "status": "processed",
        "finding_id": finding_id,
        "severity": severity,
        "isolation": isolation,
        "s3_bucket": BUCKET_NAME,
        "s3_key": object_key,
        "notification": "published"
    }
