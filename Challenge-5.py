class LogAnalyzer:
    def count_error(self):
        count =0
        with open("alerts.txt","r") as f:
            lines = f.readlines()
            for line in lines:
                if line.startswith("Error"):
                    count += 1
        return count

o1 = LogAnalyzer()
print(o1.count_error())

