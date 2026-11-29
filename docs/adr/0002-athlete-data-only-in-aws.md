# Athlete data lives only in AWS

This repo is public, so the Profile, Plan, Log, and Garmin data never enter it or any other git host. They live on the EC2 instance and in one S3 bucket (versioned, encrypted at rest, public access blocked, reachable only through the instance's IAM role). S3 versioning is the backup and the record of past file versions, which is why there is no git history of the athlete's files.

## Consequences

- Deleting all athlete data means deleting every object version in the bucket plus the instance volume, not just the current files. This is a script, not a manual step.
- The server has no inbound ports; access is through SSM Session Manager.
- **Exception before deploy:** until the coach is deployed, a temporary copy of real athlete data may live on the development machine, only under the git-ignored `private/` folder. Deploying moves it to AWS and deletes the local copy. Garmin responses committed as test fixtures are scrubbed of anything personal first.
