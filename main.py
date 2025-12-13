from stats import returnWords, getLetterCounts, dictToList

def sort_on(items):
  return items["val"]


with open("./books/frankenstein.txt") as f:
  book = f.read()
  print("============ BOOKBOT ============")
  print("Analyzing book found at books/frankenstein.txt...")
  print("----------- Word Count ----------")
  print(f"Found {returnWords(book)} total words")
  print("--------- Character Count -------")
  charactersDict = getLetterCounts(book)
  charactersList = dictToList(charactersDict)
  sortedChars = sorted(charactersList, key=sort_on, reverse=True)
  for char in sortedChars:
    print(char['name'] + ": " + str(char['val']))



