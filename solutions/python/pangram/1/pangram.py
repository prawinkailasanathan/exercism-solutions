def is_pangram(sentence):
    sentence=sentence.lower()
    letters=set()
    for char in sentence:
        if char.isalpha()== True:
            letters.add(char)
        else :
            continue
    if len(letters)==26:
          return True
    else:
         return False
            