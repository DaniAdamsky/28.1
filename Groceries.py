count:int = 0
total:int = 0
while True:
    price = int(input("Enter price: "))
    total += price
    count += 1
    if count >= 1000:
        print("Total price: ", total)
        print("Total count: ", count)
        break