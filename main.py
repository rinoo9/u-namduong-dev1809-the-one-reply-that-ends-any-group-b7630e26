"""One mock-official ruling, delivered once, for a chat past saving."""

import os


REPLY = (
    "Per group bylaws \u00a74, caps-lock arguments pause until both sides "
    "apologize to the admin's houseplant, which saw everything and said nothing."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    destination = os.path.join(output_dir, "entry.txt")
    with open(destination, "w", encoding="utf-8") as handle:
        handle.write(REPLY + "\n")
    print(REPLY)


if __name__ == "__main__":
    main()
