"""Generating pyramids in python."""

print("Center Pyramid")
for i in range(5):
    x = "x"
    x = x*i
    print(f"{x:^10}")

print('\nInverted Pyramid')
for i in range(5):
    x='x'
    x=x*(5-i)
    print(f"{x:^10}")

print('\nLeft Pyramid')
for i in range(5):
    x='x'
    x=x*i
    print(f"{x:<10}")

print('\nRight Pyramid')
for i in range(5):
    x='x'
    x=x*i
    print(f"{x:>10}")
