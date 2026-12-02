class UndergroundSystem:

    def __init__(self):
        self.check_ins = {} 
        self.routes = defaultdict(lambda: [0,0])
        

    def checkIn(self, id: int, stationName: str, t: int) -> None:
        # adds a customer: (stationName, t) to the check ins dict 
        # is there a poossiblility two checkins for the same customer can happen at the same time as the input (maybe as a bug or smth)
        if id not in self.check_ins or self.check_ins[id][1] != t: 
            self.check_ins[id] = (stationName, t)
            
        

    def checkOut(self, id: int, stationName: str, t: int) -> None:
        if id in self.check_ins: 
            start_station, start_time = self.check_ins.pop(id) 
        duration = t - start_time 
        self.routes[(start_station, stationName)][0] += duration 
        self.routes[(start_station, stationName)][1] += 1 
        # we are popping everytime from check in dictionary to keep things cleaner, so there will only be one existing check in thats unpopped on the check in dictionary each time 

        # so when we checkout, we are only possibly popping one thing and therefor we put it in the routes 

        # there is no possibility of there being any more than one stations in the check in dictionary     

        # what to clarify in the interview: 
        # 1. confirm whether its guaranteed that every other check in happens only after a user has checked out 
        # 2. confirm regardless of the "time" that was set, it basically means "now?"


    def getAverageTime(self, startStation: str, endStation: str) -> float:
        total_time, count = self.routes[(startStation, endStation)]
        return total_time / count 

        


# Your UndergroundSystem object will be instantiated and called as such:
# obj = UndergroundSystem()
# obj.checkIn(id,stationName,t)
# obj.checkOut(id,stationName,t)
# param_3 = obj.getAverageTime(startStation,endStation)