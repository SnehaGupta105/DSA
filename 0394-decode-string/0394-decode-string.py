class Solution:
    def decodeString(self, s):
        stack =[]
        current_string=""
        current_num=0
        for i in s:
            if i.isdigit():
                current_num =current_num*10 + int(i)
            elif i=="[":
                stack.append((current_string, current_num))
                current_string=""
                current_num =0
            elif i=="]":
                previous_string, number =stack.pop()
                current_string = previous_string+ current_string * number
            else:
                current_string += i
        return current_string