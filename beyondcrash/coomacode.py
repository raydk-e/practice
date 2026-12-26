spam = ['apples', 'bananas', 'tofu', 'cats']

def commacod(spam):
    newstring= ''
    for item in spam:
        if spam.index(item) == len(spam) -1:
            newstring = newstring + ', and ' + item
        elif spam.index(item) == 0:
            newstring =  item
        else:
            newstring = newstring + ', ' + item

    return newstring

print(commacod(spam))





