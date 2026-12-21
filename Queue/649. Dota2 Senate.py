class Solution:
    def predictPartyVictory(self, senate: str) -> str:
        if not senate:
            return ""

        if len(senate) == 1:
            if senate[0] == "R":
                return "Radiant" 
            else:
                return "Dire"

        if "D" not in senate:
            return "Radiant"
        
        if "R" not in senate:
            return "Dire"

        n = len(senate)
        radiant = deque()
        dire = deque()
        
        for i in range(n):
            if senate [i] == "R":
                radiant.append(i)
            else:
                dire.append(i)

        while radiant and dire:
            radiant_index = radiant.popleft()
            dire_index = dire.popleft()
        
            if radiant_index < dire_index:
                radiant.append(radiant_index + n)
            else:
                dire.append(dire_index + n)

        if radiant:
            return "Radiant"
        else:
            return "Dire"