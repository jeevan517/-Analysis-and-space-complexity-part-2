def countdown(n):
    # Show cuurrent value
    print("Entering function, n =", n)

   #Base case
    if n == 0:
     print("Reached 0 stop recursion")
     return


# Recursive call
    countdown(n - 1)
    # Runs after returning form recursion
    print("Exiting function, n =", n)


# Main program
print("Program started\n")

countdown(5)

print("\nProgram finished")
