class Solution(object):
    def toggleLightBulbs(self, bulbs):
        result=set()
        for i in bulbs:
            if i in result:
                result.remove(i)
            else:
                result.add(i)
        return sorted(result)