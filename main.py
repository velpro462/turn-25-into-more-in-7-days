#!/usr/bin/env python3
"""Entry for make.fun's 'Turn $25 Into More in 7 Days: One Line' bounty.

Writes one concrete, checkable 7-day plan to /output/entry.txt.
"""

import os

ENTRY = (
    # The plan: $12 flyers + $13 tools = the $25 split; $15/job, 2 jobs a
    # day, $150 gross target by Sunday; free first window as the fallback.
    "Print 100 flyers for $12, spend $13 on a squeegee and bucket, offer "
    "$15 window cleaning door-to-door today; two jobs a day repays the $25 "
    "by Tuesday and targets $150 by Sunday \u2014 if nobody bites, clean the "
    "first window free for referrals."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
