# 16: Change gate with load classification

**What to build:** Every proposed Plan change is classified by code, not the model: Adds load needs the athlete's approval with buttons; Load-neutral and Reduction apply right away. Each outcome is logged.

**Blocked by:** 08, 15

**Status:** ready-for-agent

- [ ] A propose-Plan-change tool is the only way the model changes the Plan
- [ ] Adds load = week's total planned time goes up (Problem area Sessions included), any Session's Intensity goes up, or two hard Sessions newly land on consecutive days
- [ ] A table of before/after Plans with the expected class drives the tests, one line per case, run through the Coach event interface
- [ ] Adds load sends Approve/Reject buttons; Reductions and Load-neutral changes apply immediately
- [ ] Every outcome, including rejections, writes a Plan change entry: before and after, why, who started it, load class, whether approved
