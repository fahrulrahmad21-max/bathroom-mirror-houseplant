import os

PART_A = "You're not behind, "
PART_B = "you're a houseplant with deadlines: "
PART_C = "water, sunlight, floss, "
PART_D = "and stop reading emails in bed."
LINE = PART_A + PART_B + PART_C + PART_D

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
