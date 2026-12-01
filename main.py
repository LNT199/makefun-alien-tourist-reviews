"""A grumpy alien tourist's one-star review of Earth's password ritual."""

import os
import sys


def main():
    """Check the review is a valid one-liner, then print and file it."""
    review = "★☆☆☆☆ They force you to invent a secret word, then lock you out for forgetting the secret word they forced you to invent."
    if not 1 <= len(review) <= 200:
        sys.exit("Review must be between 1 and 200 characters long.")
    if not review.startswith("★"):
        sys.exit("Review must open with a star rating.")
    print(review)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(review)


if __name__ == "__main__":
    main()
