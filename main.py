meme_dict = {
            "CRINGE": "Something weird or embarrassing",
            "LOL": "Laugh Out Loud",
            "6 7": "A phrase from the song Doot Doot",
            "IDK": "I don't know"
            }
word = input("Введите непонятное слово (большими буквами!): ").upper()
if word in meme_dict.keys():
    print(meme_dict[word])
else:
    print("I sincerely apologize, but I do not have that word in our dictionary")
