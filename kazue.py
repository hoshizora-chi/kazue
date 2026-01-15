input_variables = {
    "mood": 20,
}

variables = [
    ["hue", "oranye", 0, 255, "linear"],
    ["hue", "biru", 0, 255, "r-linear"],
    ["brightness", "terang", 0, 255, "linear"],
    ["brightness", "gelap", 0, 255, "r-linear"],
    ["mood", "senang", 1, 100, "linear"],
    ["mood", "sedih", 1, 100, "r-linear"]
]

rules = [
    [["sedih"], "biru"],
    [["sedih"], "gelap"],
    [["senang"], "oranye"],
    [["senang"], "terang"],
]

internal_variables = {}
output_variables = {}
results = {}

# fuzzifying
for parent, name, dom_min, dom_max, func in variables:
    if parent in input_variables:
        x = input_variables[parent]
        if func == "linear":
            if x > dom_max:
                internal_variables[name] = 1
            elif x < dom_min:
                internal_variables[name] = 0
            else:
                internal_variables[name] = (x-dom_min) / (dom_max-dom_min)
        elif func == "r-linear":
            if x > dom_max:
                internal_variables[name] = 0
            elif x < dom_min:
                internal_variables[name] = 1
            else:
                internal_variables[name] = (dom_max-x) / (dom_max-dom_min)
        else:
            raise Exception("Unrecognized function")
    else:
        output_variables[name] = [parent, dom_min, dom_max, func]


def process_condition(condition):
    res = 0
    if len(condition) == 1:
        res = internal_variables[condition[0]]
    else:
        lnode = condition[0]
        if isinstance(lnode, str):
            lval = internal_variables[lnode]
        elif isinstance(lnode, list):
            lval = process_condition(lnode)
        else:
            lval = 0

        rnode = condition[2]
        if isinstance(rnode, str):
            rval = internal_variables[rnode]
        elif isinstance(rnode, list):
            rval = process_condition(rnode)
        else:
            rval = 0

        opr = condition[1]

        if opr == "AND":
            res = min(rval, lval)
        elif opr == "OR":
            res = max(rval, lval)

    return res


for condition, result_variable in rules:
    alpha_predicate = process_condition(condition)
    parent, dom_min, dom_max, func = output_variables[result_variable]
    z = 0
    if func == "linear":
        z = alpha_predicate * (dom_max - dom_min) + dom_min
    elif func == "r-linear":
        z = dom_max - alpha_predicate * (dom_max - dom_min)

    if parent not in results:
        results[parent] = []
    results[parent].append([z, alpha_predicate])

final = {}
for name, val in results.items():
    res1 = 0
    res2 = 0
    for z, alpha_predicate in val:
        res1 += alpha_predicate * z
        res2 += alpha_predicate
    final[name] = res1/res2

print("Fuzzified Variables: ", internal_variables)
print("Output: ", final)
