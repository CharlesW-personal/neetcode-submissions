class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        
        pairs = sorted(zip(position, speed), reverse = True)

        fleets = [(target-pairs[0][0])/pairs[0][1]]

        for i in pairs:
            time = (target-i[0])/i[1]
            
            while fleets and time > fleets[-1]:
                fleets.append(time)
        
        return len(fleets)