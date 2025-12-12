def convert():
    fileBin = open("NewTimetableBinWithSpace.txt", mode="r", encoding="UTF-8")
    fileXML = open("TimetableXML.xml", mode="w", encoding="UTF-8")
    fileXML.write('<?xml version="1.0" encoding="utf-8"?>\n')
    fileXML.write("<timetable>\n")
    s = fileBin.read().split("\n")
    in_lessons = False
    first_day = True
    for i in range(len(s)):
        if not s[i].strip():
            continue
        s[i] = s[i].replace("{", "").replace("}", "").replace("[", "").replace("]", "").replace("'", "").rstrip(",")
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
            continue
        elif key == "day":
            if not first_day:
                if in_lessons:
                    fileXML.write("    </lessons>\n")
                    in_lessons = False
                fileXML.write("  </day>\n")
            first_day = False
            fileXML.write("  <day>\n")
            fileXML.write("    <name>" + value + "</name>\n")
        elif key == "lessons":
            fileXML.write("    <lessons>\n")
            in_lessons = True
        elif in_lessons and key == "time":
            fileXML.write("      <lesson>\n")
            fileXML.write("        <time>" + value + "</time>\n")
        elif in_lessons and key in ["subject", "teacher", "location"]:
            fileXML.write("        <" + key + ">" + value + "</" + key + ">\n")
            if key == "location":
                fileXML.write("      </lesson>\n")
    if in_lessons:
        fileXML.write("    </lessons>\n")
    fileXML.write("  </day>\n")
    fileXML.write("</timetable>\n")
    fileBin.close()
    fileXML.close()
if __name__ == "__main__":
    convert()