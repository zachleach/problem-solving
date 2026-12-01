#!/bin/bash

# 1.sh
# 2026.12.01, by @zachleach

cat input | sort | uniq -c | sort -rn | tail -3

# ... | head -3
#     7 780
#     6 638
#     6 129

# 780 * 638 * 129 => 64195560

# ... | tail -3
#     2 856
#     1 606
#     1 567

# 856 * 606 * 567 => 294123312

