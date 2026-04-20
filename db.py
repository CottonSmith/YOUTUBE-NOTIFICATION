import json

def write_to_json(what_write, where_write):
  with open(where_write, "w", encoding= "cp1251") as my_file:
    json.dump(what_write, my_file, indent=4)



def read_json(where_read):
  with open(where_read, "r", encoding="cp1251") as my_file:
    file_contents = my_file.read()

  file_contents = json.loads(file_contents)
  return file_contents




