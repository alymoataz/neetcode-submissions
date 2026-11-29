class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        sortedpositions = sorted(zip(position, speed), key=lambda t: -t[0])
        
        n = len(position)
        times = [0] * n  
        
        for i in range(n):
            pos, spd = sortedpositions[i]
            times[i] = (target - pos) / spd
            
        count = 0
        max_t = 0
        for time in times:
            if time > max_t:  
                count += 1
                max_t = time
        return count