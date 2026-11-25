class RecentCounter:

    def __init__(self):
        self.cutoff = 3000
        self.pings = []
        

    def ping(self, t: int) -> int:
        i = 0
        c = 0
        found_place = False
        while i < len(self.pings):
            if self.pings[i] > t:
                self.pings.insert(t, i)
                i += 1
                c += 1
                found_place = True
                break
            else:
                if self.pings[i] - (t - self.cutoff) >= 0:
                    c += 1
                i += 1

        if not found_place:
            self.pings.append(t)
            return c + 1
        return c


# Your RecentCounter object will be instantiated and called as such:
# obj = RecentCounter()
# param_1 = obj.ping(t)

