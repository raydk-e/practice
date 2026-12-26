# 8-9. Magicians: Make a list of magician’s names . Pass the list to a function
# called show_magicians(), which prints the name of each magician in the list .

magician_names = ["Kalandi", "Bunu", "Rangila", "Gaju"]
def show_magicians(magician_names):
    print("The magicians are: ")
    for magician_name in magician_names:
        print(magician_name)

show_magicians(magician_names)

# 8-10. Great Magicians: Start with a copy of your program from Exercise 8-9 .
# Write a function called make_great() that modifies the list of magicians by add
# ing the phrase the Great to each magician’s name . Call show_magicians() to
# see that the list has actually been modified .
new_magician_names = []

def make_great(magician_names):
    while magician_names:
        magician_name = magician_names.pop()
        new_magician_names.append("great "+magician_name)


make_great(magician_names)

print("Now name of magician are: ")
show_magicians(new_magician_names)


# 8-11. Unchanged Magicians: Start with your work from Exercise 8-10 . Call the
# function make_great() with a copy of the list of magicians’ names . Because the
# original list will be unchanged, return the new list and store it in a separate list .
# Call show_magicians() with each list to show that you have one list of the origi
# nal names and one list with the Great added to each magician’s name

magician_names = ["Kalandi", "Bunu", "Rangila", "Gaju"]
make_great(magician_names[:])
show_magicians(magician_names)
show_magicians(new_magician_names)
