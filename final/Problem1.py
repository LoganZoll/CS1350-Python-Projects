purchases = [
    ("food", 12.5),
    ("books", 30.0),
    ("food", 7.5),
    ("games", 20.0),
    ("books", 15.0),
]
empty=[]
def total_by_category(purchases):
    return_dict = {}
    for purchase in purchases:
        category = purchase[0]
        price = purchase[1]
        return_dict[category] = return_dict.get(category, 0) + price

    return return_dict

print(total_by_category(purchases))
print(total_by_category(empty))