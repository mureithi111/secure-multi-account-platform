# WAF and HTTPS Integration Validation

## Result: PASS WITH DOCUMENTED LIMITATION

### WAF association
- Web ACL: SecurePlatformAppWebACL
- ALB: secure-platform-app-alb
- Association: Verified
- Managed Common Rule Set: Enabled
- Managed SQLi Rule Set: Enabled
- Rate limit: 100 requests per 5 minutes per IP
- Rate-limit action: Block

### WAF logging
- CloudWatch log group: aws-waf-logs-secure-platform-app
- Logging configuration: Verified
- SQLi and XSS BLOCK events: Confirmed in CloudWatch.

### HTTPS security tests
| Test | Response | WAF decision |
|---|---|---|
| SQL injection | HTTP 403 | BLOCK |
| XSS | HTTP 403 | BLOCK |

Both requests were sent over HTTPS and matched the expected AWS managed WAF rules.

### TLS limitation
The ALB uses an imported self-signed certificate because no domain
was available for public ACM certificate validation. HTTPS works,
but browsers will show a certificate trust warning.

### Rate-limit limitation
The rate-based rule is configured for 100 requests per 5 minutes
per IP. Previous tests did not demonstrate an actual rate-based
BLOCK event. Enforcement remains unverified.

### Evidence
- waf-alb-association.json
- waf-logging-configuration.json
- https-sqli-test.txt
- https-xss-test.txt
- waf-block-events.json

### Conclusion
WAF association, logging, HTTPS SQLi blocking and HTTPS XSS
blocking are verified. Rate-limit enforcement and public
certificate trust remain documented limitations.
