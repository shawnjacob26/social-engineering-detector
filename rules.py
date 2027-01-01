import csv

def load_signs(path):
    """ Return a dictionary of phrases and points from a CSV file.
    >>> signs = load_signs("signs.csv")
    >>> signs["gift card"]
    1
    """
    signs = {}

    with open(path) as file:
        for row in csv.DictReader(file):
            signs[row["phrase"]] = int(row["points"])
    
    return signs

WARNING_SIGNS = load_signs("signs.csv")

def find_signs(message):
    """ Return a list of the warning signs that appear in the message.
   
    >>> find_signs("Act now! Buy a gift card.")
    ['gift card', 'act now']
    >>> find_signs("Want to study for the midterm?")
    []
    """
    message = message.lower()
    all_signs = []

    for sign in WARNING_SIGNS:
        if sign in message:
            all_signs.append(sign)
    
    return all_signs

def score_message(message):
    """ Return the total points of all warning signs in message.

    >>> score_message("Act now! Buy a gift card.")
    2
    >>> score_message("Want to study for the midterm?")
    0
    """
    all_signs = find_signs(message)
    total_score = 0

    for sign in all_signs:
        total_score += WARNING_SIGNS[sign]
    
    return total_score

