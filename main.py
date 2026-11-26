import os

text = "Introducing the Miniature Zen Garden: raked parmesan, one whole anchovy meditating on a basil leaf. It's not a topping, it's a lifestyle, and it costs $34."

out = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(text)
