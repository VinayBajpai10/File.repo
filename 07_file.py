word = "donkey"

with open("words.txt","r") as f:

    content = f.read()

contentNew = content.replace(word,"######")

with open("words.txt","w") as f:
    f.write(contentNew)