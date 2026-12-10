"""The Houseplant's Long Memory — one-line note from a neglected houseplant.

The plant stays polite on the surface and cutting underneath, uses one
concrete detail of plant life (fallen leaves as a count of the days since
it was last watered), and never explains itself.
"""

POLITE_OPENING = "No hurry \u2014 "
COUNT_DETAIL = "I've been keeping count in fallen leaves, "
LAST_LEAVES = "and I'm down to my last three."

LINE = POLITE_OPENING + COUNT_DETAIL + LAST_LEAVES

assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} chars"

with open("/output/entry.txt", "w") as handle:
    handle.write(LINE)
