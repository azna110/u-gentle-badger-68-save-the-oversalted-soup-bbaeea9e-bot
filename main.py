import os

TEXT = """1. Ladle 1 litre of broth into a jug; refrigerate it to season tomorrow's soup.
2. Add 1 litre unsalted water, 400 g frozen peas or rinsed canned beans, and 1 small diced potato. Simmer 10 minutes, until tender.
3. Taste. If still harsh, swap another 500 ml broth for 500 ml water; simmer 3 minutes.
4. Stir in 2 teaspoons lemon juice or vinegar, 1 teaspoon sugar, and 100 ml cream or plain yogurt. Warm 1 minute; do not boil.
5. Serve over unsalted rice or with plain bread, plus black pepper and fresh herbs if handy.
Why: swapping salty broth for unsalted liquid and food truly dilutes the salt; acid and fat soften its bite.
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
