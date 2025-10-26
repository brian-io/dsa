if __name__ == "__main__":
    # Compares the running time of a list compared to a generator
    import time

    # Generator function creates an iterator of odd numbers between n and m
    def odd_gen(n, m):
        while n < m:
            yield n
            n += 2

    # builds a list of odd numbers between n and m
    def odd_lst(n, m):
        lst = []
        while n < m:
            lst.append(n)
            n += 2
        return lst

    # The time it takes to perform sum on an iterator

    t1 = time.time()
    sum(odd_gen(1, 1000000))
    print("Time to sum an iterator: %f" % (time.time() - t1))

    # the time it takes to build and sum a list
    t1 = time.time()
    sum(odd_lst(1, 1000000))
    print("Time to build and sum a list: %f" % (time.time() - t1))

    # The performance improvement as a result of using generators is because the values are
    # generated on demand, rather than saved as a list in memory.
    # A calculation can begin before all the elements have been generated and elements are
    # generated only when they are needed.
    # Generators never return a value other than None.
    # Typically, generator objects are used in for loops.
    # We can create a generator expression, which, apart from replacing square brackets
    # with parentheses, uses the same syntax and carries out the same operation as list
    # comprehensions.
    # Generator expressions, however, do not create a list, they create a generator object.
    # This object does not create the data, but rather creates that data on demand.

    lst1 = [1,2,3,4]

    gen1 = (10**i for i in lst1)

    lsc = [10**i for i in lst1]

    print(gen1)

    print(lsc)

    for x in gen1:
        print(x)