letter='''Dear<|name|>
you are selected!
<|Date|>'''

print(letter.replace("<|name|>","harry").replace("|<Date|>","24 oct 2005"))