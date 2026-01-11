def avg(data):
    """Function for calculate average in list or tuple"""

    if not data:
        return None
    elif isinstance(data, (list,tuple)):
        return sum(data)/len(data)
    else:
        raise TypeError("Please Enter a Tuple or list")
    
