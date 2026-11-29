# 09: AWS infrastructure

**What to build:** The AWS home for the coach exists: a small Graviton EC2 instance with no inbound ports, reached through SSM Session Manager; one S3 bucket with versioning, SSE-S3 encryption and public access blocked; an IAM role that lets only the instance reach the bucket.

**Blocked by:** 08

**Human prerequisite:** Create or choose the AWS account and credentials (a `/wizard` script can walk through it).

**Status:** ready-for-agent

- [ ] The instance has no inbound security-group rules; a shell is reachable through SSM only
- [ ] The bucket is versioned, encrypted at rest, public access blocked, and reachable only through the instance role
- [ ] Infrastructure is described as code in the repo with no secrets in it; the choice of tool is made in this ticket
- [ ] A short runbook says how to connect and how to tear everything down
