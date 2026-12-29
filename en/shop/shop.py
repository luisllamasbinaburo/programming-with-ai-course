manual = {
    "Returns": "Unused items can be returned within 30 days.",
    "Warranty": "Products have a three-year warranty.",
}
stock = {("lamp", "blue"): 2, ("lamp", "red"): 0}

def lookup(question, product=None):
    text = question.casefold()
    sources = {}
    log = []
    if any(w in text for w in ("return", "refund", "postage")):
        sources["Returns"] = manual["Returns"]
    if "warranty" in text:
        sources["Warranty"] = manual["Warranty"]
    for color in ("blue", "red"):
        if color in text:
            if not product:
                return {}, [], "Which product do you mean?"
            log.append((product, color))
            count = stock.get((product, color))
            if count is not None:
                sources["Warehouse"] = f"{color} {product}, {count} units"
    return sources, log, ""

question = "I bought a lamp 20 days ago and haven't used it. Can I return it? Any in blue?"
if __name__ == "__main__":
    data, calls, notice = lookup(question, "lamp")
    print(data)
    print(calls)

# Output:
# {'Returns': 'Unused items can be returned within 30 days.', 'Warehouse': 'blue lamp, 2 units'}
# [('lamp', 'blue')]
