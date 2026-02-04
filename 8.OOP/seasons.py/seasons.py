import inflect
import sys

from datetime import date
from validator_collection import validators, errors

p = inflect.engine()


def main():
    try:
        print(convert(input("Date of Birth: ")))
    except (errors.CannotCoerceError, errors.EmptyValueError):
        sys.exit("Invalid date")


def convert(dob, today=None):
    if today is None:
        today = date.today()
   
    dob = validators.date(dob, coerce_value=True)

    tdelta = today - dob
    minutes = p.number_to_words(tdelta.days * 24 * 60, andword="")

    return f"{minutes.capitalize()} minutes"


if __name__ == "__main__":
    main()
