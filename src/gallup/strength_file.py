def get_strengths_from_file(file_path):
    with open(file_path, "r") as f:
        strengths = [st.strip() for st in f.read().split("\n") if st]
    return strengths


def get_people_name_from_path(people_path: str) -> str:
    return people_path.split("/")[-1].split(".txt")[0]
