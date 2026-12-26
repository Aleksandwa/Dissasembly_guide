# Test report: MODEL

Copy this file to the model folder as `test_report.md`. One table per run. Newest run first.

| | |
|---|---|
| Date | YYYY-MM-DD |
| Exact model and machine type on the label | |
| Guide version (git commit) | |
| Done by | robot / human / robot with human help |
| Robot, gripper and camera | |
| Reached state | `Sxx_...` |
| Result | whole device apart / stopped / damaged |

## Steps that did not match the guide

One row per difference. Leave the table empty if every step was right.

| Step | Guide says | Real device | Fix for the guide |
|---|---|---|---|
| `T03_...` | 4 screws, 7 mm | 5 screws, one under the label | count 5, add the place |

## Measured on the real device

Only values that were really measured. They can replace `not_stated` in the guide.

| Step | What | Value |
|---|---|---|
| `T03_...` | screw positions in mm, same zero point as `coordinate_frame` | `[[33, 92], [142, 101]]` |
| `T03_...` | screw size | M2x4 |
| `T02_...` | force to open the case, in N | |

## Problems and safety

What broke, got hot, slipped or needed a human.
