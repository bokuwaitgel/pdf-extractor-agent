#!/usr/bin/env python
import subprocess
import sys

# Run prisma generate
result = subprocess.run([sys.executable, "-m", "prisma", "generate"], capture_output=True, text=True)
if result.returncode != 0:
    print("Error generating Prisma client:", result.stderr)
    sys.exit(1)
print("Prisma client generated successfully")