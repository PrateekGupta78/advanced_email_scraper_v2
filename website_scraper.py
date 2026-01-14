def get_websites(file_path):
    websites = []

    with open(file_path, "r") as file:
        for line in file:
            url = line.strip()
            if url:
                websites.append(url)

    return websites