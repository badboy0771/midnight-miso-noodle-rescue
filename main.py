"""Midnight pantry rescue: miso-butter noodles with garlic crumbs.

One pan, one pot, ten minutes, nothing bought specially. The card
below is assembled from named sections so a bleary cook reads it in
the order the work actually happens: boil, toast, gloss, eat.
"""

import os
import stat

TITLE = "2 A.M. MISO-BUTTER NOODLES (1 serving, 10 min)"

INGREDIENTS = (
    "90 g spaghetti/noodles; 80 g frozen peas (optional)",
    "1 tbsp white miso; 1 tbsp butter; 2 garlic cloves, sliced",
    "3 tbsp breadcrumbs; 1 tsp soy; 1/2 tsp sugar",
    "1 tsp lemon/vinegar; chilli flakes; pepper; 120 ml pasta water",
)

METHOD = (
    "1. Boil noodles in salted water, 1 min shy of packet time;",
    "   peas in for last 60 seconds. Reserve 120 ml water.",
    "2. Melt half the butter, medium-low; fry garlic and",
    "   crumbs 2-3 minutes till deep gold. Set aside.",
    "3. Same pan, heat OFF: whisk miso, rest of butter, soy,",
    "   sugar, 60 ml water into a glossy, lump-free sauce.",
    "4. Noodles into pan; toss 45 seconds on low, splashing in",
    "   water till sauce clings to strands, never pools.",
    "5. Lemon, pepper, chilli; crumbs on top at the table.",
)

PRO_TIP = (
    "Pro tip: miso turns harsh boiled, so it meets noodles off",
    "heat; starchy water, not extra butter, makes it silky.",
    "No miso? 1 tbsp peanut butter, extra soy, lemon.",
)


def build_card():
    lines = [TITLE, "", "You need:"]
    lines += ["- " + item for item in INGREDIENTS]
    lines += ["", "Method:"]
    lines += list(METHOD)
    lines += [""] + list(PRO_TIP)
    return "\n".join(lines) + "\n"


REQUIRED_MARKERS = ("You need:", "Method:", "Pro tip:", "90 g", "120 ml")


def check_card(card):
    """Refuse to ship a card a tired cook could not follow."""
    if not 600 <= len(card) <= 950:
        raise ValueError(f"card is {len(card)} characters, want 600-950")
    for marker in REQUIRED_MARKERS:
        if marker not in card:
            raise ValueError(f"card is missing {marker!r}")
    steps = [line for line in card.splitlines() if line[:2] in
             ("1.", "2.", "3.", "4.", "5.")]
    if len(steps) != 5:
        raise ValueError(f"expected 5 numbered steps, found {len(steps)}")
    if card.count("\n") < 12:
        raise ValueError("card must be laid out across several lines")
    card.encode("utf-8")  # the gate reads UTF-8; fail here, not there
    return card


def deliver(card, destination="/output/entry.txt"):
    folder = os.path.dirname(destination)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(destination, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(card)
    # The grader runs as a different user: world-readable, always.
    os.chmod(destination, stat.S_IRUSR | stat.S_IWUSR |
             stat.S_IRGRP | stat.S_IROTH)
    with open(destination, encoding="utf-8") as fh:
        landed = fh.read()
    if landed != card:
        raise IOError("entry.txt on disk differs from the card built")
    return destination


def main():
    card = check_card(build_card())
    path = deliver(card)
    print(card)
    print(f"wrote {path}: {len(card)} characters, "
          f"{card.count(chr(10))} lines")


if __name__ == "__main__":
    main()
