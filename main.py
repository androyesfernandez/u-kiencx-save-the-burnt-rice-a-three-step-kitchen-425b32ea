"""Cold Halt, Shield, Bread Steam.

A scorched pot keeps cooking itself from stored heat, so the rescue
starts by arresting the damage before touching the rice. Then the
clean upper layer is lifted away in broad sheets, leaving a thin
sacrificial shield over the crust so no burnt flecks ride along.
Finally a bread slice under a tight seal steams the grains loose and
soaks up the smoky edge, and one gentle fluff finishes the job.
"""

import os

LINE = (
    "1. Set pot base in 2cm cold water 2 min to halt scorch creep. "
    "2. Lift top 2/3 in wide sheets to a warm bowl, leaving a 1cm "
    "shield over crust; never scrape. 3. Sprinkle 2 tsp hot water, "
    "lay 1 fresh bread slice flat on top, seal tightly 8 min, "
    "discard bread, fluff once."
)


def main():
    # Write exactly the rescue text, utf-8, no trailing newline added.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
