"""Write the 3 December 2026 world-news summary image to /output/entry.png.

The program copies the bundled image verbatim and uses no network.
"""

import os
import shutil

SOURCE_IMAGE = "image.png"
OUTPUT_IMAGE = "/output/entry.png"


# Copy the file verbatim without using the network.
def copy_image(source: str, destination: str) -> int:
    shutil.copyfile(source, destination)
    return os.path.getsize(destination)


def main() -> None:
    script_directory = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(script_directory, SOURCE_IMAGE)

    os.makedirs(os.path.dirname(OUTPUT_IMAGE), exist_ok=True)
    bytes_copied = copy_image(source, OUTPUT_IMAGE)

    with open(source, "rb") as source_file:
        source_bytes = source_file.read()
    with open(OUTPUT_IMAGE, "rb") as output_file:
        output_bytes = output_file.read()

    if bytes_copied != len(source_bytes) or output_bytes != source_bytes:
        raise OSError(f"Copy verification failed for {OUTPUT_IMAGE}")


if __name__ == "__main__":
    main()
