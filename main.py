#attempt

# class Solution:
#     def reverseWords(self, s: str) -> str:
#         reversedlist = []
#         start,end = len(s)-1, len(s)-1
#         #loop until string traversed
#         while start >= 0:
#             #trim whitespace
#             while s[start] == " ":
#                 if start == 0: break
#                 start-=1
#             #assign end and start to the start of a word in string
#             end = start
#             #while valid character, iterate until start of word found
#             while s[start] != " ":
#                 start -= 1
#                 if start == -1: break
#             #capture the word and append it to beginning of list
#             word = s[start+1:end+1]
#             reversedlist.append(word)

#         #convert list to string with delimeter " "
#         return " ".join(reversedlist) 

# my version debugged, extract words end to start
class Solution:
    def reverseWords(self, s: str) -> str:
        reversedlist = []
        start = len(s) - 1

        while start >= 0:
            # Skip whitespace
            while start >= 0 and s[start] == " ":
                start -= 1

            if start < 0:
                break

            # Mark end of current word
            end = start

            # Move to one position before the word
            while start >= 0 and s[start] != " ":
                start -= 1

            # Capture word
            word = s[start + 1:end + 1]
            reversedlist.append(word)

        return " ".join(reversedlist)


# utilizing split function, but reduces algorithmic thinking
class Solution:
    def reverseWords(self, s: str) -> str:
        words = s.split()
        res = []

        for i in range(len(words) - 1, -1, -1):
            res.append(words[i])
            if i != 0:
                res.append(" ")

        return "".join(res)