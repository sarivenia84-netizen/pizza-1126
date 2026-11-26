import os

text = "Introducing the Miniature Zen Garden: raked parmesan, one whole anchovy meditating on a basil leaf. It's not a topping, it's a lifestyle, and it costs 4."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(text)