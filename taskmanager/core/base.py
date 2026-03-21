import json

def get_id(filename, id):
    records = get_all(filename)
    
    for line in records:
        if line["id"] == id:
            return line

def get_all(filename):
    try:
        with open(filename, "r") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        with open(filename, "w") as file:
            json.dump([], file)
        return []
    
def create(filename, data):
    records = get_all(filename)
    records.append(data)

    with open(filename, "w") as file:
        json.dump(records, file, indent=4)

def update(filename, id, new_data):
    records = get_all(filename)
    modified_line = None
    for line in records:
        if line["id"] == id:
            line.update(new_data)
            modified_line = line
        
            with open(filename, "w") as file:
                json.dump(records, file, indent=4)
            
            break
        
    return modified_line

def delete(filename, id):
    records = get_all(filename)
    for i, record in enumerate(records):
        if record["id"] == id:
            records.pop(i)
            break
    
    with open(filename, "w") as file:
        json.dump(records, file, indent=4)