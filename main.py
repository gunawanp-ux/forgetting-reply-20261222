"""Funniest one-line excuse for forgetting to reply (200 characters max)."""

LINE = (
    "Sorry, I read your text in the shower, delivered a perfect reply "
    "to the shampoo bottle, and my brain filed it under 'sent' — it has "
    "been confidently wrong ever since."
)


def main() -> None:
    assert len(LINE) <= 200, len(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
