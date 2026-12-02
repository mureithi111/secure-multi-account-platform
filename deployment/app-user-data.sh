#!/bin/bash
set -euxo pipefail

dnf update -y
dnf install -y nginx

mkdir -p /usr/share/nginx/html

cat > /usr/share/nginx/html/index.html <<'HTML'
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Secure Multi-Account Cloud Platform</title>
</head>
<body>
  <h1>Secure Multi-Account Cloud Platform</h1>
  <p>Phase 5 application security demonstration.</p>
  <p>Application hosted on Amazon Linux 2023 behind an Application Load Balancer.</p>
  <p>Traffic protection: AWS WAF managed rules and rate limiting.</p>
  <form method="get" action="/">
    <label for="q">Test input:</label>
    <input id="q" name="q" type="text">
    <button type="submit">Submit</button>
  </form>
</body>
</html>
HTML

cat > /etc/nginx/conf.d/default.conf <<'NGINX'
server {
    listen 80 default_server;
    server_name _;
    root /usr/share/nginx/html;
    index index.html;

    location = /health {
        default_type text/plain;
        return 200 "healthy\n";
    }

    location / {
        try_files $uri $uri/ =404;
    }
}
NGINX

systemctl enable nginx
systemctl restart nginx

echo "Phase 5 application startup completed."
