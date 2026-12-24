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

list_drugs(labels)