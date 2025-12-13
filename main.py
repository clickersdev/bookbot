from stats import returnWords, getLetterCounts, dictToList
import sys 


def sort_on(items):
  return items["val"]

if not len(sys.argv) >= 2:
  print("Usage: python3 main.py <path_to_book>")
  sys.exit(1)


with open(sys.argv[1]) as f:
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



