"""Write the worst-advice one-liner to /output/entry.txt."""

import os

ENTRY = 'Grandma said gasoline takes paint off anything — one spark later it had taken the paint, my eyebrows, and my $600 deposit.'

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
