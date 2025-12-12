def convert():
    fileBin = open("NewTimetableBinWithSpace.txt", mode="r", encoding="UTF-8")
    fileYAML = open("Timetable.yaml", mode="w", encoding="UTF-8")
    s = fileBin.read().split("\n")
    in_lessons = False
    for i in range(1, len(s)-1):
        if not s[i].strip():
            continue
        s[i] = s[i].replace("{", "").replace("}", "").replace("[", "").replace("]", "").rstrip(",")
        s[i] = s[i].replace("'", "")
        if ":" in s[i]:
            parts = s[i].split(":", 1)
            key = parts[0].strip()
            value = parts[1].strip()
        else:
            key = s[i].strip()
            value = ""
        if not key:
            continue
        if key == "timetable":
            fileYAML.write("timetable:\n")
        elif key == "day":
            fileYAML.write("- day: " + value + "\n")
            in_lessons = False
        elif key == "lessons":
            fileYAML.write("  lessons:\n")
            in_lessons = True
        else:
            if in_lessons == True:
                if key == "time":
                    fileYAML.write("    - " + key + ": " + value + "\n")
                else:
                    fileYAML.write("      " + key + ": " + value + "\n")
            else:
                fileYAML.write("   " + key + ": " + value + "\n")
    fileYAML.close()
if __name__ == "__main__":
    convert()
