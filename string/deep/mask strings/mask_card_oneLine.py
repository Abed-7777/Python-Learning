def mask_card(card):
    return "".join(" " if c == " " else "*" for c in card[:-4]) + card[-4:]

print(mask_card("1234 5678 9012 3456")) 