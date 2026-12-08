def natural_numbers():
    num = 1
    while True:
        yield num
        num += 1

# Extract only first 8
gen = natural_numbers()
for _ in range(8):
    print(next(gen))