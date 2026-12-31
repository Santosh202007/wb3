from chain import *

# Two transactions within existing balances.
chain.append(mine(3, [tx("Asha", "Meena", 10),
                      tx("Ravi", "Asha", 5)], chain[-1]["hash"]))

show(chain)
print(validate(chain))
print(balances(chain))
