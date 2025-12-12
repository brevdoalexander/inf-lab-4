def convert():
  fileJSON = open("Timetable.json", mode="r", encoding="UTF-8")
  fileBIN = open("NewTimetableBinWithSpace.txt", mode="w", encoding="UTF-8")
  fileBIN.write("{\n")
  s = fileJSON.read().split("\n")
  for i in range(1,len(s)-1):
      if '\"' in s[i] and s[i].find('\"') < s[i].find(':'):
          s[i] = s[i][:s[i].find(":")].replace('\"', '\'') + s[i][s[i].find(':'):]
      if i+2 == len(s):
          s[i] = s[i].replace(',','')
      if i+2 == len(s):
          s[i] = s[i] + '\n}'
      fileBIN.write(s[i]+"\n")
  fileBIN.close()
if __name__ == "__main__":
    convert()