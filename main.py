#       
#    Imperialist Competitive Algorithm (ICA) Implementation
#
#       AmirHossein Heidari | Daniel Hoori
#            4011111        |   4011110
#



import numpy as np
import random as rn
import string



CONSTANTS = {
    "COUNTRIES_COUNT": 100,
    "EMPIRES_COUNT": 10,
    "COUNTRY_COLORS": [[1, 0, 0], [0, 1, 0], [0, 0, 1]],
    "ADJ_MATRIX": [
        [0, 1, 1, 0, 0, 1, 0, 0, 0, 0], 
        [1, 0, 0, 0, 0, 0, 1, 1, 0, 0], 
        [1, 0, 0, 1, 0, 0, 0, 0, 1, 0], 
        [0, 0, 1, 0, 1, 0, 0, 1, 0, 0], 
        [0, 0, 0, 1, 0, 1, 1, 0, 0, 0], 
        [1, 0, 0, 0, 1, 0, 0, 0, 0, 1], 
        [0, 1, 0, 0, 1, 0, 0, 0, 1, 0], 
        [0, 1, 0, 1, 0, 0, 0, 0, 0, 1], 
        [0, 0, 1, 0, 0, 0, 1, 0, 0, 1], 
        [0, 0, 0, 0, 0, 1, 0, 1, 1, 0], 
    ]
}





def random_name(prefix="Colony", length=1):
    return f"{prefix}_{''.join(rn.choices(string.ascii_uppercase, k=length))}"

def colour(color):
    return "R" if color == [1, 0, 0] else "G" if color == [0, 1, 0] else "B"

def random_selection(P):
    r = rn.random()
    C = np.cumsum(P)
    index = [i for i, x in enumerate(C) if r <= x]
    return index[0]







def create_countries():
    countries = []
    for _ in range(CONSTANTS["COUNTRIES_COUNT"]):
        color = CONSTANTS["COUNTRY_COLORS"][np.random.randint(0, 3)]
        countries.append({
            "name": random_name("Colony"),
            "color": color,
            "cost": 0
        })
    return countries



def create_empires(countries):
    empires = []
    imperialists = countries[:CONSTANTS["EMPIRES_COUNT"]]
    colonies = countries[CONSTANTS["EMPIRES_COUNT"]:]

    for imperialist in imperialists:
        empires.append({
            "name": ''.join(rn.choices(string.ascii_uppercase, k=2)),
            "imperialist": imperialist,
            "colonies": [],
            "cost": 0
        })

    i = 0
    while i < len(colonies):
        colony = colonies[i]
        imperialist_idx = np.random.randint(0, CONSTANTS["EMPIRES_COUNT"])
        empire = empires[imperialist_idx]
        if len(empire["colonies"]) < 9:
            empire["colonies"].append(colony)
            i += 1

    return empires








def calc_empire_cost(empire):
    countries = [empire["imperialist"]] + empire["colonies"]
    costs = [0] * len(countries)

    for i in range(len(countries)):
        conflicts = CONSTANTS["ADJ_MATRIX"][i]
        for j, conflict in enumerate(conflicts):
            if conflict == 1 and countries[i]["color"] == countries[j]["color"]:
                costs[i] += 1
        countries[i]["cost"] = costs[i]

    empire["cost"] = sum(costs)
    return empire







def absorb(empires):
    for empire in empires:
        colonies = empire["colonies"]
        for i, colony in enumerate(list(colonies)):
            if colony["cost"] < empire["imperialist"]["cost"]:
                empire["colonies"].append(empire["imperialist"])
                empire["imperialist"] = colony
                del empire["colonies"][i]
        empire = calc_empire_cost(empire)
    return empires








def iteration(empires, min_index, empires_costs):
    weakest_empire = empires[min_index]
    P = np.divide(empires_costs, empires_costs.sum())
    P = np.flip(P, 0)

    colonies_costs = np.array([c["cost"] for c in weakest_empire["colonies"]])
    weakest_colony_index = np.argmax(colonies_costs)
    weakest_colony = weakest_empire["colonies"][weakest_colony_index]

    winner_idx = random_selection(P)
    winner = empires[winner_idx]

    if winner["colonies"]:
        cheapest_idx = np.argmin([c["cost"] for c in winner["colonies"]])
        old_colony = winner["colonies"][cheapest_idx]
        winner["colonies"][cheapest_idx] = weakest_colony
        weakest_empire["colonies"][weakest_colony_index] = old_colony

    return empires


def competition(empires):
    empires = [calc_empire_cost(empire) for empire in empires]
    costs = np.array([empire["cost"] for empire in empires])
    min_index = np.argmin(costs)

    iteration_count = 0
    while costs[min_index] > 0:
        empires = iteration(empires, min_index, costs)
        empires = [calc_empire_cost(empire) for empire in empires]
        costs = np.array([empire["cost"] for empire in empires])
        min_index = np.argmin(costs)
        iteration_count += 1
        print(iteration_count, costs[min_index])

    return empires[min_index]









countries = create_countries()
empires = create_empires(countries)
empires = absorb(empires)

for empire in empires:
    print(f"Empire_{empire['name']} | Total cost: {empire['cost']}")
    print(f"Imperialist: {colour(empire['imperialist']['color'])}")

    for colony in empire["colonies"]:
        print(f"{colour(colony['color'])} | Cost: {colony['cost']}")

    print()

print("\nStarting competition...")

winner = competition(empires)

print("*" * 100)
print(f"Winner => Empire_{winner['name']}")
print(colour(winner['imperialist']['color']))

for colony in winner["colonies"]:
    print(colour(colony["color"]))
