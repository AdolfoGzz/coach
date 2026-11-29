# 10: Deploy under systemd with an S3 mirror

**What to build:** The coach runs on EC2, always on, restarting by itself after a crash. Profile, Plan and Log files upload to S3 after every change and the SQLite file nightly. The local data from development moves to AWS and the local copy is deleted.

**Blocked by:** 09

**Status:** ready-for-agent

- [ ] The coach runs under systemd with auto-restart and survives a reboot
- [ ] Every file change uploads to S3; the SQLite file uploads nightly; S3 keeps past versions
- [ ] Secrets live on the instance outside the repo
- [ ] A one-time migration copies `private/` data to the instance and bucket, verifies it, and then deletes the local copy
- [ ] A redeploy procedure exists and is documented
- [ ] The process writes a heartbeat a separate process can read
