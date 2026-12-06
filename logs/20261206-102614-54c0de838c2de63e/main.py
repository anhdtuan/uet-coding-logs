def uses_only(word,available):
  w=set(word.lower())
  for i in w:
    if(i not in available.lower()):
      return False
  return True
def uses_all(word,required):
  w=set(required.lower())
  for i in w:
    if(i not in word.lower()):
      return False
  return True
word=input()
letters=input()
print(uses_only(word,letters))
print(uses_all(word,letters))