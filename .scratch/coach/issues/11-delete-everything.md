# 11: Delete-everything script

**What to build:** One script deletes all athlete data: every object version in the bucket and the instance volume.

**Blocked by:** 10

**Status:** ready-for-agent

- [ ] Deletes every object version and delete marker, not just current objects
- [ ] Deletes or destroys the instance volume
- [ ] Asks for explicit confirmation before running
- [ ] Verified end to end against a throwaway test bucket and instance
