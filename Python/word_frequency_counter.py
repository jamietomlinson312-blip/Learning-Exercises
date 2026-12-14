# A python script for counting the frequency of words in a string

sampleString1 = '''But soft what light through yonder window breaks
It is the east and Juliet is the sun
Arise fair sun and kill the envious moon
Who is already sick and pale with grief '''
sampleString2 = "and, 12!"

punctuation = (",", ".", "!", "?")

def wordCounter(string):
    a,b,c,d = punctuation # unpack tuple into variables
    if string == "": # exits program if string is empty
        print("Empty string") 
        exit()
    counts = {} # create empty dictionary
    words = string.replace(a, "").replace(b, "").replace(c, "").replace(d, "") # removing punctuation
    words = words.strip().lower().split() # takes string argument and strips whitespace, lowers case and splits into individual words as a list
    for word in words: # looping through the words list and adding to the counts dictionary
        counts[word] = counts.get(word, 0) + 1 
    wordList = ([(v,k) for k,v in counts.items()]) # list comprehension, loops through counts items to return a list of tuples
    sortedList = sorted(wordList, reverse=True) # sorting the list by value, in reverse order. If key sorted, list sorted alphabetically
    for val, key in sortedList:
        print(f"Word: {key} .... Frequency: {val}") # looping through sortedList and outputting results using f-string
    
#wordCounter(sampleString1)

# using file handling

def wordCounterFile(textFile):
    a,b,c,d = punctuation 
    counts = {} 
    with open(textFile, "r") as fhand: # opens textFile in to read and parses each line of text using a for loop
        for line in fhand:
            words = line.replace(a, "").replace(b, "").replace(c, "").replace(d, "") 
            words = words.strip().lower().split() 
            for word in words: 
                counts[word] = counts.get(word, 0) + 1 # adds words from each line into the dictionary
        wordList = ([(v,k) for k,v in counts.items()]) 
        sortedList = sorted(wordList, reverse=True) 
        for val, key in sortedList[:10]: # list slicing to output the top 10 occurring words
            print(f"Word: {key} .... Frequency: {val}") 

wordCounterFile("sample_data.txt")

