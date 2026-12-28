"""One-image program: the cat who definitely didn't touch the sofa.

Copies the bundled entry.png (1024x1024, under the 1 MiB gate: an orange
tabby sitting bolt upright with huge innocent eyes beside the sofa arm
it shredded, stuffing out, fur everywhere, one thread still on its paw)
to the output directory. Deterministic: same bytes every run.
"""

import os
import shutil


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    shutil.copyfile(src, os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
