Intuitive Explanation
  Rather than looping backwards through the string character-by-character and manually filtering extra spaces, I separated the problem into three clean steps using these methods. 
    i.	Isolate the words with .split()
    ii.	Flip their order with .reverse()
    iii.	Recombine them with a single space using " ".join(). 
    
Time Complexity
  s.split(), scans every character once, has a time complexity of O(n).
  words.reverse(), swaps characters from the end to the middle, has a time complexity of O(n)
  " ".join(words), loops over all characters to give us the end result, has a time complexity of O(n).
  
                      O(n) + O(n) + O(n) = O(3n) = O(n)
                      
  Therefore, the time complexity is O(n).

Space Complexity
  The list words stores every character that isn’t a space from s, which has n number of characters. 
  Therefore, the space complexity is O(n).
