from chain import *
from chain import validate as validate_structure
from copy import deepcopy

def validate(chain):
    # Keep all the original hash, proof-of-work and link checks.
    status = validate_structure(chain)
    if status != "Chain is VALID":
        return status

    # Replay the transactions in order.
    bal = {}
    for i, b in enumerate(chain):
        for t in b["transactions"]:
            sender, receiver, amount = t["from"], t["to"], t["amount"]
            if type(amount) is not int or amount <= 0:
                return f"Block {i} INVALID: amount must be a positive integer"
            if sender != "SYSTEM":
                if amount > bal.get(sender, 0):
                    return f"Block {i} INVALID: insufficient balance for {sender}"
                bal[sender] = bal.get(sender, 0) - amount
            bal[receiver] = bal.get(receiver, 0) + amount
    return "Chain is VALID"

print("Original:", validate(chain))

valid_chain = deepcopy(chain)
valid_chain.append(mine(3, [tx("Asha", "Meena", 10),
                           tx("Ravi", "Asha", 5)], valid_chain[-1]["hash"]))
print("Affordable transactions:", validate(valid_chain))

invalid_chain = deepcopy(chain)
invalid_chain.append(mine(3, [tx("Asha", "Ravi", 500)],
                          invalid_chain[-1]["hash"]))
print("Overspending:", validate(invalid_chain))

# Reproduce the fully re-mined tampering example.
tampered = deepcopy(chain)
tampered[1]["transactions"][0]["amount"] = 500
tampered[1] = mine(1, tampered[1]["transactions"], tampered[0]["hash"])
tampered[2] = mine(2, tampered[2]["transactions"], tampered[1]["hash"])
print("Re-mined tampering:", validate(tampered))
