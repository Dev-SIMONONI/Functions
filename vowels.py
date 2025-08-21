def vowels (text):
     vowel = 0
     if "a" in text:
          vowel+=1
     if "e" in text:
          vowel+=1
     if "i" in text:
          vowel+=1
     if "o" in text:
          vowel+=1
     if "u" in text:
          vowel+=1
     print(f"{text} has {vowel} vowels letters")

    
vowels("python is fun")
          
