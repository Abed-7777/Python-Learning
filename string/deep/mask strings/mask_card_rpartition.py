def mask_card(card):
    head, _, tail = card.rpartition(" ")
    # mask every non-space char in the head, keep spaces where they are
    masked_head = "".join(" " if c == " " else "*" for c in head)
    return masked_head + " " + tail

card = "1234 5678 9012 3456"
print(mask_card(card))   # **** **** **** 3456 
