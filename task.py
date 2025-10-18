# string-analyzir

sentence = input("Enter a sentence: ")
def analyze_text(sentence):
    length = len(sentence)
    upper = sentence.upper()
    first_char = sentence[0] if length > 0 else ''
    last_char = sentence[-1] if length > 0 else ''
    return length,upper,first_char,last_char
print(analyze_text(sentence))
    

# story creation
name = input("Enter a name: ")
place = input("Enter a place: ")
object = input("Enter an object: ")
feelings = input("Enter feelings: ")

def make_story(name, place, object, feelings):
    story = f"Once upon a time in {place}, there was a person named {name}. One day, {name} found a mysterious {object}. This discovery made {name} feel very {feelings}."
    return story
print(make_story(name, place, object, feelings))

# word format

word = input("Enter a word: ")

def format_word(word):
    title = word.title()
    reverse = word[::-1]
    vowel_replace = word.replace('a','*').replace('e','*').replace('i','*').replace('o','*').replace('u','*').replace('A','*').replace('E','*').replace('I','*').replace('O','*').replace('U','*')
    return title, reverse, vowel_replace
print(format_word(word))