import os

text = "Introducing the Miniature Zen Garden: raked parmesan, one whole anchovy meditating on a basil leaf. It's not a topping, it's a lifestyle, and it costs $34."

os.makedirs(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(text)