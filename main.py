"""One-line ramen recipe, 200 characters — make.fun entry.

Judge order: complete recipe first (broth, noodles, tare, toppings,
one memorable trick), then cookable tonight, then the trick. So the
broth is a rotisserie shortcut with a real simmer time, the tare
carries amounts, the noodles carry seconds, and the trick is the
last thing read: garlic chips fried in the chicken-skin fat, using
the bird the broth already came from. No pet detail: in a recipe
brief a dog would steal the subject and break cookability.
"""
import os


def get_line():
    broth = (
        "Simmer rotisserie bones, ginger and scallions 25 minutes; "
        "whisk 1 tbsp miso, 1 tsp tahini, chilli oil as tare; "
    )
    # Revision: the trick stays last and unexplained — garlic chips
    # in chicken-skin fat is the detail a cook remembers; any clause
    # after it would be the explanation the brief penalises.
    trick = "garlic chips fried in chicken-skin fat."
    finish = f"boil ramen 90 seconds; top with 6.5-minute egg, {trick}"
    return broth + finish


def main():
    line = get_line()
    assert 1 <= len(line) <= 200, len(line)
    assert "\n" not in line
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
