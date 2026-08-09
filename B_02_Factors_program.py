# Functions go here

def statement_generator(statement, decoration):
    print(f"\n{decoration * 5} {statement} {decoration * 5}")


# Displays instructions
def instructions():
    statement_generator("Instructions", "-")

    print("""
Instructions:
- Enter a number between 1 and 200 to factor.
- Enter 'xxx' at any time to quit the program.
""")


# Asks user for an integer between 1 and 200.
def num_check(question):
    error = "Please enter a number that is between 1 and 200 inclusive.\n"

    while True:
        response = input(question).lower()

        # Allow the user to quit
        if response == "xxx":
            return response

        try:
            response = int(response)

            if 1 <= response <= 200:
                return response
            else:
                print(error)

        except ValueError:
            print(error)


# Works out factors, returns sorted list
def factor(var_to_factor):
    """Generates a list of factors for a given integer"""
    factors_list = []

    # square root the number to work out when to stop looping.
    var_squareroot = var_to_factor ** 0.5
    stop = int(var_squareroot) + 1

    for item in range(1, stop):

        # check to see if the item is a factor
        if var_to_factor % item == 0:
            factors_list.append(item)

            # Calculate partner
            partner = int(var_to_factor / item)

            # Add partner to the list (but prevent duplicate entries)
            if partner not in factors_list:
                factors_list.append(partner)

    # return the sorted list
    factors_list.sort()
    return factors_list


# Main Routine

statement_generator("The Ultimate Factor Finder", "-")

# Display instructions if requested
want_instructions = input("\nPress <enter> to read the instructions "
                          "or any key to continue ")

if want_instructions == "":
    instructions()

while True:

    comment = ""

    # ask user for number to be factorised
    to_factor = num_check("\nEnter an integer (or xxx to quit): ")

    if to_factor == "xxx":
        break

    # get factors for integers that are 2 or more
    elif to_factor != 1:
        all_factors = factor(to_factor)

    # Set up comment for unity
    else:
        all_factors = ""
        comment = "One is UNITY!  It only has one factor.  Itself :)"

    # comments for squares / primes

    # Prime numbers have only two factors
    if len(all_factors) == 2:
        comment = f"{to_factor} is a prime number"

    # check if the list has an odd number of factors
    elif len(all_factors) % 2 == 1:
        comment = f"{to_factor} is a perfect square"

    # Set up headings
    if to_factor > 1:
        heading = f"Factors of {to_factor}"
    else:
        heading = "One is special..."

    # output factors and comment
    print()
    statement_generator(heading, "*")
    print(all_factors)
    print(comment)

print("Thank you for using the factors calculator")