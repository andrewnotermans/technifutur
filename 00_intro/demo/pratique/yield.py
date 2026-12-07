def sheep(n):
    for i in range(n):
        yield f"{i+1} sheep..."

for s in sheep(1000000):
    print(s)


def sheep(n):
    flock = []
    for i in range(n):
        flock.append(f"{i+1} sheep...")
    return flock

print(sheep(100000))