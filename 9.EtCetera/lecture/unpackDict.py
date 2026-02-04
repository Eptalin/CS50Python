def total(galleons, sickles, knuts):
    return (galleons * 17 + sickles) * 29 + knuts

# Using '**coins' unpacks the dictionary into named key-value pairs.
# Even if the order is different, the names ensure it works.
# The dict must contain just the 3 expected by the function.
coins = {"sickles": 50, "knuts": 25, "galleons": 100}
print(total(**coins), "knuts")