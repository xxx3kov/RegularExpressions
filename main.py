import re
import csv
from decorators.decorator1 import logger


@logger
def open_file():
    with open("phonebook_raw.csv", encoding="utf-8") as f:
        rows = csv.reader(f, delimiter=",")
        contacts_list = list(rows)
    return contacts_list


@logger
def processing_contacts(contacts_list):
    contacts_dict = {}
    for contacts in contacts_list:
        fio = " ".join(contacts[:3]).split()
        phone_pattern = (
            r"(\+7|8)?[-\s(]*?(\d{3})[-\s)]*?(\d{3})[-\s]*?(\d{2})[-\s]*?"
            r"(\d{2})([\s,()]*?(доб\.)\s*(\d+)[\s)]*)?")
        replacement_pattern = r"+7(\2)\3-\4-\5 \7\8"
        phones = re.sub(phone_pattern, replacement_pattern, contacts[5])
        full_contacts = fio + contacts[3:5] + [phones] + contacts[6:]
        key = (full_contacts[0], full_contacts[1])
        if key not in contacts_dict:
            contacts_dict[key] = full_contacts
        else:
            for i, value in enumerate(full_contacts):
                contacts_dict[key][i] = contacts_dict[key][i] or value
    return list(contacts_dict.values())


@logger
def write_file(result_list):
    with open("phonebook.csv", "w", encoding="utf-8") as f:
        datawriter = csv.writer(f, delimiter=",")
        datawriter.writerows(result_list)


if __name__ == "__main__":
    contacts_list = open_file()
    result_list = processing_contacts(contacts_list)
    write_file(result_list)
