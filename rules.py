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

