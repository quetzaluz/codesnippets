class RecentCounter:

    def __init__(self):
        self.cutoff = 3000
        self.start = 0
        self.end = 0
        self.pings = []
        

    def ping(self, t: int) -> int:
        while (self.start < self.end) and (t - self.pings[self.start] > self.cutoff):
            self.start += 1
        self.pings.append(t)
        self.end += 1
        return self.end - self.start


# Your RecentCounter object will be instantiated and called as such:
# obj = RecentCounter()
# param_1 = obj.ping(t)

