# mplement count_up_to(n), where n is a non-negative integer,
# so that it yields the numbers 1 through n inclusive, then stops.
# When n is 0, the generator should yield nothing.

def count_up_to(n):
    # Yield numbers here
    if n!=0:
        for num in range(1,n+1):
            yield num
    else:
        pass
print(list(count_up_to(5)))


