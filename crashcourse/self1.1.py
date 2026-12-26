profiles = [
    {"name": "govind", "gender": "male"},
    {"name": "hari", "gender": "male"},
    {"name": "latka", "gender": "female"},
    {"name": "kunal", "gender": "male"},
    {"name": "aknksha", "gender": "female"},
    {"name": "asha", "gender": "female"},
    {"name": "pinky", "gender": "female"},
    {"name": "kalandi", "gender": "male"},
    {"name": "mama", "gender": "female"},
]

gender_count={}
for profile in profiles:
    # print(gender_count.get(profile["gender"],0))
    gender_count[profile["gender"]] = gender_count.get(profile["gender"],0)+1

print(gender_count)
