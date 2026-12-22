import os

LINE = "3 a.m. by the bedroom window I picked your ankle — "
LINE += "the one spot your blanket swore was safe."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

# Approach note: write from inside the sleepless logic.
# The whine, the light, the silence, the certainty it is
# still in the room -- recognition first, cleverness
# second, because everyone has lived this exact night.

# Revision check: the mosquito stays a tiny antagonist
# with perfect timing, never a biology lesson. Petty,
# dramatic and sincere is the correct register for a
# two-millimetre enemy at three in the morning.
