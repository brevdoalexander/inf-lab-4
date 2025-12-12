def convert():
  import yaml
  with open("NewTimetableBinWithSpace.txt", "r", encoding="UTF-8") as f:
      text_data = f.read()
  parsed_data = yaml.safe_load(text_data)
  yaml_output = yaml.safe_dump(parsed_data, allow_unicode=True, sort_keys=False)
  with open("Timetable2.yaml", "w", encoding="UTF-8") as f:
      f.write(yaml_output)
if __name__ == "__main__":
    convert()