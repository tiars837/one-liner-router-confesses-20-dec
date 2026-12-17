"""One Line: Your Wi-Fi Router Finally Confesses.

Writes the router's confession to /output/entry.txt.
"""

import os
import shutil

LINE = (
    "I kill the Wi-Fi during every finale because you paused 47 times "
    "to ask 'wait, who is that?' — you don't get the ending."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    # Clear only the contents; the grader mounts /output itself.
    for name in os.listdir(output_dir):
        path = os.path.join(output_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    target = os.path.join(output_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    # Gate self-check: 1-280 UTF-8 characters, not whitespace-only.
    with open(target, encoding="utf-8") as fh:
        written = fh.read()
    assert written == LINE
    assert 1 <= len(written) <= 280
    assert written.strip()


if __name__ == "__main__":
    main()
