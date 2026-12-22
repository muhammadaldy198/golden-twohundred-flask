# SPDX-License-Identifier: MIT
import os

# Golden Two-Hundred Decigram: 200g, 36.0g fragrance + 164g alcohol.
# Vanilla heaviest 6.0g, bergamot smallest 0.4g. Checkpoints 14.0/29.3/36.0.
RECIPE = (
    "Golden Two-Hundred Decigram, a J'adore-inspired perfume for "
    "one 200g bottle, cosmetic-grade oils only, never food "
    "extracts. Weigh on a 0.1g scale into 164g perfumer's "
    "alcohol, base first: vanilla 6.0g, musk 4.0g, cedar 2.4g, "
    "blackberry 1.6g; scale checkpoint 14.0g, reweigh if it "
    "misses. Heart next: jasmine 4.3g, rose 3.6g, "
    "lily-of-the-valley 2.1g, tuberose 1.4g, freesia 1.2g, plum "
    "1.1g, orchid 0.9g, violet 0.7g; checkpoint 29.3g. Top last: "
    "pear 1.9g, magnolia 1.4g, melon 1.3g, peach 1.2g, mandarin "
    "0.5g, bergamot 0.4g, smallest because it shouts; checkpoint "
    "36.0g fragrance. If any supplier IFRA limit is lower, cut "
    "that note to the limit and top up with alcohol. Cap, shake "
    "daily the first week, cure cool and dark 28 days; paper-test "
    "day 7 and 21, pear first, jasmine-rose heart, vanilla-musk "
    "trail. Patch test one spray on your inner forearm, wait 24 "
    "hours, wash off if it itches."
)


def main():
    # Gate: UTF-8 text of 1 to 900 characters, not only white space.
    assert 1 <= len(RECIPE) <= 900
    assert RECIPE.strip() == RECIPE
    for note in ("pear", "melon", "magnolia", "peach", "mandarin",
                 "bergamot", "jasmine", "lily-of-the-valley", "tuberose",
                 "freesia", "rose", "orchid", "plum", "violet", "musk",
                 "vanilla", "cedar", "blackberry"):
        assert note in RECIPE, note
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
