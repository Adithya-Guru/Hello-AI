from textblob import TextBlob

start = input("Enter your name!")

print("Hello",start,"I am your AI assistant!")

goodorbad = input("How is your day going?")

blob=TextBlob(goodorbad)

if blob.sentiment.polarity > 0:
    print("I'm glad to know you're doing good!")
elif blob.sentiment.polarity < 0:
    print("Im sorry to hear that, eat biryani and everything will be okay")
else:
    print("Please be a bit more clear")