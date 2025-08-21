student_data = {'id1': {'name': ['sara'], 'class':['v'], 'subjcect_intergration': ['english, math, sience']}, 'id2': {'name': ['david'], 'class':['v'], 'subjcect_intergration': ['english, math, sience']},'id3': {'name': ['sara'], 'class':['v'], 'subjcect_intergration': ['english, math, sience']},'id4': {'name': ['surya'], 'class':['v'], 'subjcect_intergration': ['english, math, sience']},}

result = {}

for key, value in student_data.items():
    if value not in result.values():
        result[key] = value

print(result)