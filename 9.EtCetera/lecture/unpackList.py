def total(galleons, sickles, knuts):
    return (galleons * 17 + sickles) * 29 + knuts


# Using '*coins' unpacks the list into the 3 elements.
# If the list has too few/many elements, it will fail.
coins = [100, 50, 25]
print(total(*coins), "knuts")
