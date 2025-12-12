def convert():
  import json
  with open("Timetable.json", "r", encoding="UTF-8") as file:
      data = json.load(file)
  json_text = json.dumps(data, ensure_ascii=False, indent=2)
  json_text = json_text.replace('"', "'")
  with open("NewTimetableBinWithSpace2(1).txt", "w", encoding="UTF-8") as file:
      file.write(json_text)
if __name__ == "__main__":
    convert()