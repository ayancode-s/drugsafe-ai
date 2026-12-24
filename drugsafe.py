labels = [
    {"name": "Ibuprofen", "purpose": "pain reliever",
     "warnings": "May cause severe stomach bleeding. Do not use if you have had an allergic reaction to pain relievers."},
    {"name": "Paracetamol", "purpose": "pain reliever and fever reducer",
     "warnings": "Severe liver damage may occur if you take more than the maximum daily amount."},
    {"name": "Cetirizine", "purpose": "antihistamine",
     "warnings": "Drowsiness may occur. Avoid alcohol. Be careful when driving."},
    {"name": "Warfarin", "purpose": "anticoagulant",
     "warnings": "Can cause major or fatal bleeding. Many drugs and foods interact with it."},
]

def list_drugs(labels):
    '''Print every drug as a numbered list with its purpose'''
    for num,label in enumerate(labels, start = 1):
        print (f"{num}. {label['name']} ({label['purpose']})")

def find_drug(labels, name):
    """Return the drug dictionary whose name matches, or None if not found."""
    for label in labels:
        if label['name'].lower() == name.lower():
            return label
    return None

def search_labels(labels, keyword):
    '''Return a list of drug names whose warnings mention the keyword'''
    matches = []
    for label in labels:
        if keyword.lower() in label['warnings'].lower():
            matches.append(label['name'])
    return matches


drug = find_drug(labels, "warfarin")
assert drug["purpose"] == "anticoagulant"

missing = find_drug(labels, "aspirin")
assert missing is None

drowsy = search_labels(labels, 'drowsiness')
assert drowsy == ['Cetirizine']

bleeding = search_labels(labels, 'bleeding')
assert bleeding == ['Ibuprofen', 'Warfarin']

headache = search_labels(labels, 'headache')
assert headache == []
print("All tests passed")

#Now user interface

while True:
    print()
    print("1. List all drugs")
    print("2. Look up a drug")
    print("3. Search warnings")
    print("4. Quit")
    choice = input("Choose 1-4: ")

    if choice == "1":
        list_drugs(labels)

    elif choice == "2":
        name = input("Drug name: ")
        drug = find_drug(labels, name)
        if drug is None:
            print("Drug not found")
        else:
            print(drug["warnings"])

    elif choice == "3":
        word = input("Search warnings for: ")
        results = search_labels(labels, word)
        if results:
            print("Drugs mentioning that word:", results)
        else:
            print("No drugs mention that word")

    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Please choose 1-4")