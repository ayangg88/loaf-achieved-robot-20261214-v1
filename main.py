"""Loaf Achieved — entry program.

Copies the bundled entry.png (a tiny flour-dusted kitchen robot proudly
hoisting a hilariously lopsided sourdough loaf) to /output/entry.png.
The image is exactly 1024x1024 and under 1 MiB.
"""

import os
import shutil


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    os.makedirs("/output", exist_ok=True)
    destination = "/output/entry.png"
    shutil.copyfile(source, destination)
    print(f"wrote {destination} ({os.path.getsize(destination)} bytes)")


if __name__ == "__main__":
    main()
