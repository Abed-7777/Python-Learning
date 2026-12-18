def mask_card(card, visible=4):
    return "".join(" " if c == " " else "*" for c in card[:-visible]) + card[-visible:] 

print(mask_card("1234 5678 9012 3456"))              
print(mask_card("1234 5678 9012 3456", visible=6)) 