# ================================================
# INTERACTIVE PROBLEM TEMPLATE
# ================================================

# *args:
#     Allows a function to accept any number of
#     positional arguments.
#
#     def ask(*args):
#         Packs the arguments into a tuple.
#
#     print(*args):
#         Unpacks the tuple into separate arguments.
#
# Examples:
#     ask(5)             -> prints: 5
#     ask("MUL", 5)      -> prints: MUL 5
#     ask("?", 2, 7)     -> prints: ? 2 7

# flush=True:
#     Sends the output to the judge immediately.
#     Required to prevent Idleness Limit Exceeded.


def ask(*args):
    print(*args, flush=True)
    return int(input())


def answer(*args):
    print(*args, flush=True)


# ================================================
# USAGE EXAMPLES
# ================================================

# Query with a single value:
# res = ask(50)

# Query with an operation and a value:
# res = ask("MUL", 5)

# Query with multiple values:
# res = ask("?", 2, 7)

# Submit the final answer:
# answer("!", x)
# answer("ANS", a, b)


# ================================================
# IMPORTANT NOTES
# ================================================

# 1. Follow the exact query format in the statement.
#
# 2. Never exceed the allowed number of queries.
#
# 3. Never print debug information to stdout.
#
# 4. Handle error responses according to the problem.
#
# 5. ask() currently assumes an integer response.
#    Modify the return statement if necessary:
#
#    String:
#        return input()
#
#    Multiple integers:
#        return list(map(int, input().split()))
#
# 6. Some queries permanently modify the hidden state.
#    Keep track of these changes.
