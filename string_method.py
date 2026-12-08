text = ("Practice is the key to learning anything well. When we practice every "
"day, practice becomes a habit, and a habit becomes a skill. Practice is not "
"always fun, but practice teaches us patience and persistence. Every great "
"musician, athlete, and engineer knows that success comes from steady practice."
" So if you want to improve, practice more, practice wisely, and never give up. "
"Practice today, practice tomorrow, and one day you will look back and see how "
"far practice has carried you. Practice makes progress.")
text = text.lower()
text_1 = text.replace("practice", "LJY")
print(text_1)
text_2 = text_1.split()
print(text_2)
word_number = len(text_2)
print(f"Article has {word_number} words.")
char_number = len(text)
print(f"Article has {char_number} strings.")
times = text.count("practice")
print(f"'practice' has {times} times in this article.")