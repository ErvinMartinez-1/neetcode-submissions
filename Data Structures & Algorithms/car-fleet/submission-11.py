class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars = []
        for i, pos in enumerate(position):
            cars.append((pos, speed[i]))
        
        cars.sort(reverse=True)
        fleets = []
        for pos, pace in cars:
            time = (target - pos) / pace
            if not fleets:
                fleets.append(time)
                continue
            if fleets[-1] < time:
                fleets.append(time)
        
        return len(fleets)