def line_up(name, number):
    suffix=number%100
    if suffix>=11 and suffix<=13 :
           return f"{name}, you are the {number}th customer we serve today. Thank you!"
    else:
        suffix=number%10
    if suffix==1:
           return f"{name}, you are the {number}st customer we serve today. Thank you!"
    elif suffix==2:
           return f"{name}, you are the {number}nd customer we serve today. Thank you!"
    elif suffix==3:
           return f"{name}, you are the {number}rd customer we serve today. Thank you!"
    else:
        return f"{name}, you are the {number}th customer we serve today. Thank you!"
   