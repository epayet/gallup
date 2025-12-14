import sys

from gallup import gallup
from gallup.strength_file import get_strengths_from_file, get_people_name_from_path

if __name__ == '__main__':
    person1 = sys.argv[1]
    person2 = sys.argv[2]

    strengths1 = get_strengths_from_file(person1)
    strengths2 = get_strengths_from_file(person2)

    distance = gallup.get_distance(strengths1, strengths2)
    print(f"The distance between {get_people_name_from_path(person1)} and {get_people_name_from_path(person2)} is {distance}")
