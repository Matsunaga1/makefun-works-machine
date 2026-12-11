REASONS = [
    "the database is named 'final_v2_REAL'",
    "the timezone is wrong in our favor",
    "nobody has touched the config since 2019",
]


def confession(reasons):
    # The excuse, with receipts.
    body = ", ".join(reasons[:-1]) + ", and " + reasons[-1]
    return f"It works on my machine because my machine is the only place where {body}."


def save(text, path="/output/entry.txt"):
    import os
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    return text


if __name__ == "__main__":
    print(save(confession(REASONS)))
