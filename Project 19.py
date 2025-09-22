def square_numbers(start, end):
    for num in range(start, end + 1):
        sq = num ** 2
        if sq % 2 == 0:
            print(f"Even square: {sq}")
        else:
            print(f"Odd square: {sq}")

square_numbers(1, 5)
