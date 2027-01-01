WARNING_SIGNS = {
    "gift card": 3, 
    "no interview": 2, 
    "act now": 1,
}

def find_signs(message):
    """ Return a list of the warning signs that appear in the message.
   
    >>> find_signs("No interview needed! Act now.")
    ['no interview', 'act now']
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

    >>> score_message("No interview needed! Act now.")
    3
    >>> score_message("Want to tudy for the midterm?")
    0
    """
    all_signs = find_signs(message)
    total_score = 0

    for sign in all_signs:
        total_score += WARNING_SIGNS[sign]
    
    return total_score
