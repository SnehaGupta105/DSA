class Solution(object):
    def secondHighest(self, s):
        """
        :type s: str
        :rtype: int
        """
        largest=-1
        second_largest=-1
        for i in s:
            if i.isdigit():
                number = int(i)
                if largest< number:
                    second_largest = largest
                    largest= number
                elif second_largest < number  and number != largest:
                    second_largest= number
        return second_largest