# Review the lifetime of a profile

A shared browser profile can carry website state across people and machines. For an authorized review, use a disposable workspace, test roles and a fictional preference. Keep live accounts and their session data out of the exercise.

| Stage | Review question | Minimal record |
| --- | --- | --- |
| Creation | Which device, service and role own the profile? | Pseudonymous workspace, role and storage mode |
| Use | Can a second role read or write a change? | Permission decision for each action |
| Close | What indicates that saving completed? | Last local write and sync acknowledgement |
| Revocation | What happens to a previously offline device? | Time of revocation and first reconnect observation |
| Deletion | What happens to backups and trash? | Policy scope, deadlines and separately observed results |

## Worked decision

A test member loses access to a workspace. The owner still sees a synthetic preference from that member. The first observation supports revocation for the tested role. The second supports persistence in the owner's view. Neither establishes whether a cached copy was removed from an offline device.

Write down who will dispose of local test data, exports and backups. Keep a dated deletion note instead of publishing a profile archive.

[Compare storage](profile-boundaries.md) · [Lifecycle of web storage](../browsers/profile-storage.md)
