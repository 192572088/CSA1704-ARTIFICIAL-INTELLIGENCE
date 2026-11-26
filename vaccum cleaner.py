room = ["Dirty", "Dirty"]
pos = 0

while "Dirty" in room:
    if room[pos] == "Dirty":
        room[pos] = "Clean"
        print("Cleaned Room", chr(65 + pos))
    else:
        pos = 1 - pos
        print("Moved to Room", chr(65 + pos))

print("Final State:", room)
