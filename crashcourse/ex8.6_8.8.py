# 8-6. City Names: Write a function called city_country() that takes in the name
# of a city and its country . The function should return a string formatted like this:
# "Santiago, Chile"
# Call your function with at least three city-country pairs, and print the value
# that’s returned

def city_country(city,country):
    print(city.title()+ ", " +country.title())
    print("\n")

city_country("Delhi","India")
city_country("Dhaka","Bangladesh")
city_country("Colombo","SriLanka")

# 8-7. Album: Write a function called make_album() that builds a dictionary
# describing a music album . The function should take in an artist name and an
# album title, and it should return a dictionary containing these two pieces of
# information . Use the function to make three dictionaries representing different
# albums . Print each return value to show that the dictionaries are storing the
# album information correctly .
# Add an optional parameter to make_album() that allows you to store the
# number of tracks on an album . If the calling line includes a value for the num
# ber of tracks, add that value to the album’s dictionary . Make at least one new
# function call that includes the number of tracks on an album

def make_album(name, album_title,  tracks = ''):
    albums = {
        "artist name": name.title(),
        "Album": album_title.title()
        }
    if tracks:
        albums["number of tracks"] = tracks
    return albums

sanu_album = make_album("Kumar Sanu", "Raja Hindustani")
print(sanu_album, "\n")
udit_album = make_album("Udit Narayan", "Quyamat Se Quyamat")
print(udit_album, "\n")
aziz_album = make_album("Mohmd Aziz", "Khuda Gawa", 5)
print(aziz_album, "\n")

# 8-8. User Albums: Start with your program from Exercise 8-7 . Write a while
# loop that allows users to enter an album’s artist and title . Once you have that
# information, call make_album() with the user’s input and print the dictionary
# that’s created . Be sure to include a quit value in the while loop

def make_album(name, album_title,  tracks = ''):
    albums = {
            "artist name": name.title(),
            "Album": album_title.title()
            }
    if tracks:
        albums["number of tracks"] = tracks
    return albums

while True:
    print("Enter q for any input to quit")
    name = input("Enter the name of the artist")
    if name == 'q':
        break
    album_title = input("Enter the name of the Album")
    if album_title == 'q':
        break
    tracks = input("Enter the number of the tracks")
    if tracks == 'q':
        break
    if tracks.strip()=='':
        album_info = make_album(name, album_title)
    else:
        album_info = make_album(name, album_title, tracks)
    print(album_info)
