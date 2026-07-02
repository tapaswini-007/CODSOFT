print("=" * 60)
print("      🎬 TAMIL MOVIE RECOMMENDATION SYSTEM 🎬")
print("=" * 60)

movies = {

    "Action": [
        "Leo ",
        "Vikram ",
        "Captain Miller ",
        "Garudan ",
        "Retta Thala "
    ],

    "Comedy": [
        "Lubber Pandhu ",
        "Star ",
        "Dragon ",
        "Vaa Vaathiyaar ",
        "Good Night "
    ],

    "Thriller": [
        "Por Thozhil ",
        "Maharaja ",
        "Ratsasan",
        "Viduthalai Part 2 ",
        "Mr. X "
    ],

    "Science Fiction": [
        "Ayalaan ",
        "Maanaadu ",
        "Tik Tik Tik ",
        "24",
        "Love Insurance Kompany"
    ],

    "Drama": [
        "Parking ",
        "Lover ",
        "Amaran ",
        "Tourist Family ",
        "Soorarai Pottru"
    ]

}

print("\nWelcome!")
name = input("Enter your name: ")

print(f"\nHello {name}! 👋")

print("\nAvailable Genres:")

for genre in movies:
    print("•", genre)

while True:

    choice = input("\nEnter your favourite genre: ").title()

    if choice in movies:

        print("\n🎯 Recommended Movies For You")
        print("-" * 35)

        count = 1

        for movie in movies[choice]:
            print(f"{count}. {movie}")
            count += 1

        print("-" * 35)

        feedback = input("\nDid you like these recommendations? (yes/no): ").lower()

        if feedback == "yes":
            print("\n😊 Awesome! Enjoy your movies.")
        else:
            print("\n😊 Thank you! We'll improve our recommendations.")

        another = input("\nWould you like recommendations for another genre? (yes/no): ").lower()

        if another != "yes":
            break

        print("\nChoose another genre:")

        for genre in movies:
            print("•", genre)

    else:
        print("\n❌ Genre not found.")
        print("Please choose from the available genres.")

print("\nThank you for using the Tamil Movie Recommendation System!")
print("Have a great day! 🎥")