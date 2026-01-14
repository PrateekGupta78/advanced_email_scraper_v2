def clean_data(data):
    clean = []
    seen = set()

    for item in data:
        email = item["email"].lower().strip()

        if email in seen:
            continue

        seen.add(email)
        item["email"] = email
        clean.append(item)

    return clean