text_1 = "The rain began just after lunch, soft at first, then steady. I sat by " \
"the window with a warm cup of tea, watching water slide down the glass. The " \
"street grew quiet; only a few people hurried by under shared umbrellas. I opened" \
" a book I had meant to read for months and let the afternoon pass slowly. There " \
"was nothing urgent to do, and that felt strange and pleasant at the same time." \
" When the rain finally stopped, the air smelled clean. Sometimes a wasted afternoon " \
"is exactly what you need." 
text_2 = "Many people believe that success comes from big decisions. In fact, small " \
"habits often matter more. Reading ten pages a day may seem unimportant, but after" \
" a year it becomes more than three thousand pages. Ten minutes of exercise every " \
"morning sounds tiny, yet it slowly changes your energy and mood. The key is" \
" consistency, not intensity. When a habit becomes automatic, it no longer needs " \
"willpower. Start with something so easy that you cannot fail, and let time do the rest." 
list_1 = text_1.split()
list_2 = text_2.split()
a = set(list_1)
b = set(list_2)
c = a & b
print(c)
print(c)
print(c)