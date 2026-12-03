cs = ["alice", "bob", "carol", "dave"]
math = ["carol", "eve", "alice", "frank"]

def compare_rosters(cs, math):
    return_dict = {"both": [], "either": [], "exactly_one": []}
    sets = [set(cs), set(math)]
    return_dict["both"] = sorted(sets[0] & sets[1])
    return_dict["either"] = sorted(sets[0] | sets[1])
    return_dict["exactly_one"] = sorted(sets[0] ^ sets[1])
    return return_dict

print(compare_rosters(cs, math))