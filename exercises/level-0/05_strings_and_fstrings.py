def receipt_line(item, qty, price):
    total_price = float(price) * int(qty)
    return f"{item.strip().title()} x{qty} = {total_price:.2f}"


result = receipt_line("  pen ", 3, 15)
print(result)
