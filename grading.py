from matplotlib import pyplot as plt
from typing import Any

studentdata_t = dict[str, Any]
gradesdata_t = dict[str, studentdata_t]

def grade(student: str, data: gradesdata_t) -> float:
    studentdata: studentdata_t = data[student]

    presence: float = float(studentdata["presence"])
    particip: float = float(studentdata["participation"])
    project: float = float(studentdata["project"])
    cheating: bool = bool(studentdata["cheating"])

    return (presence * particip) + (project * (not cheating))

def extract(data_dict: studentdata_t) -> tuple[list[str], list[Any]]:
    keys: list[str] = list(data_dict.keys())
    values: list = list(data_dict.values())

    return (keys, values)

def toArrayLike(data: gradesdata_t) -> list[list]:
    res: list[list] = []

    for student in data.values():
        s: list = extract(student)[1]
        res.append(s)

    return res

def viewall(data: gradesdata_t) -> None:
    dataarr: list[list] = toArrayLike(data)
    plt.plot(dataarr)
    plt.show()
