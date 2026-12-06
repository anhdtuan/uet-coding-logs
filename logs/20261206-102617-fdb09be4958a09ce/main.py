def uses_only(word, available):
    for letter in word.lower():
        if letter not in available.lower():
            return False
    return True
def uses_all(word, required):
    return uses_only(required, word)
def check_word(word, available, required):
    if len(word) < 4:
        return False
    if not uses_all(word, required):
        return False
    return uses_only(word, available)
def word_score(word, available, required):
    if not check_word(word, available, required):
        return 0
    if len(word) == 4:
        return 1
    if uses_all(word, available):
        return len(word) + 7
    return len(word)
available = input().strip()
required = input().strip()
n = int(input())
total = 0
for _ in range(n):
    w = input().strip()
    score = word_score(w, available, required)
    print(w, score)
    total += score
print("Total:", total)