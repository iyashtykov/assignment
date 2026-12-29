#!/usr/bin/env python

# The art of the exit code: 0 is a great deal, 1 is no deal
SIGNED = True

if SIGNED:
    print("DEAL! The best exit code, maybe ever. Zero problems. ZERO!")
    exit(0)

print("NO DEAL. You walked away from the table. Bad exit code. SAD!")
exit(1)
