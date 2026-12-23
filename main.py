import os

# The one toe outside the blanket is the mosquito equivalent of an open sign.
LINE = "At 3:07 a.m. by the charging cable, I bit the one toe sticking out of the blanket. Room service."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
