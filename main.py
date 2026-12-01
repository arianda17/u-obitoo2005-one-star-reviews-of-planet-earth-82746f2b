#!/usr/bin/env python3
"""Writes a 1-star review of Planet Earth to /output/entry.txt"""

def main():
    review = "1 star. Three quarters water and you can't even drink most of it."
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(review)

if __name__ == "__main__":
    main()