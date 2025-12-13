def returnWords(bookText):
  words = bookText.split()
  return len(words)

def dictToList(dict):
  list = []
  for key, val in dict.items():
    list.append({
      "name": key,
      "val": val
    })
  return list

  

def getLetterCounts(bookText):
  letters = list(bookText)
  lettersDict = {}
  for letter_ in letters:
    letter = letter_.lower()
    if letter == " ":
      continue
    if (not letter in lettersDict) :
      lettersDict[letter] = 1
    else:
      lettersDict[letter] = lettersDict[letter] + 1
  return lettersDict
