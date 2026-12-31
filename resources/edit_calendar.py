import json

ROMAN_MAP = {
    'I': 1, 'V': 5, 'X': 10, 'L': 50,
    'C': 100, 'D': 500, 'M': 1000
}

def roman_to_int(s):
    
    total = 0
    prev_value = 0
    
    for char in reversed(s.upper()):
        value = ROMAN_MAP[char]
        if value < prev_value:
            total -= value
        else:
            total += value
            prev_value = value
    return total

with open("JSON/calendar.json","r") as file:
    calendar = json.load(file)


for month in calendar:
    for k, v in month.items():
        split_v = v.split("-")
        for i, mass_name_section in enumerate(split_v):
            if mass_name_section == "":
                split_v.pop(i)
                continue

            if all(char.upper() in ROMAN_MAP.keys() for char in mass_name_section):
                split_v[i] = str(roman_to_int(mass_name_section))

        new_v = "-".join(split_v)

        month[k] = new_v

if calendar[0]:
    calendar.insert(0, dict())

with open("JSON/calendar.json", "w") as file:
    json.dump(calendar, file, indent=4)