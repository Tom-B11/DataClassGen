import json 
import os

data_classes= {}
class_names=[]
def kotlin_type(value, name= ""):
    if isinstance(value, bool):
        return "Boolean"
    elif isinstance(value, int):
        return "Int"
    elif isinstance(value, float):
        return "Double"
    elif isinstance(value, str):
        return "String"
    elif isinstance(value, list):
        return f"List<{list_type(value,name)}>"
    elif isinstance (value, dict):        
        class_name = toPascalCase(name)
   
        new_class = generate_class(class_name, value)

   
        return class_name
    if value is None:
        return "Any?"
    else: 
        return "Any"

def list_type(value, name = ""):
    types = []
    has_null = False
    for i in value:

        if i is None:
            has_null = True
            continue

        if isinstance(i, dict):
            class_name = toPascalCase(name)
            generate_class(class_name, i)
            ktype = class_name
        else:
            ktype = kotlin_type(i)
        if ktype not in types:
            types.append(ktype)
    if len(types) == 1:
        if has_null:
            return types[0] + "?"
        return types[0]
    elif len(types) == 0:
        return "Any?"
    else:
        return "Any"
    

    


def generate_class(name, obj):
    if name in class_names:
        return 
    class_names.append(name)
    lines = [f"data class {name}("]    
    fields = []
    for key, value in obj.items():
        ktype = kotlin_type(value,key)
        fields.append(f"    val {key}: {ktype}")
    lines.append(",\n".join(fields))
    lines.append(")")
    
    data_classes[name] = "\n".join(lines)



def kotlin_file_writer(folder="dataclasses"):
    os.makedirs(folder, exist_ok = True)
    package = "com.example.dataclasses"
    for class_name, code in data_classes.items():
        filename = f"{folder}/{class_name}.kt"
        with open(filename,"w") as file:
            file.write(f"package {package}\n\n")
            file.write(code)

def toPascalCase(name):
    parts = name.split("_")
    capitalized_parts = []
    for part in parts:
        capitalized = part.capitalize()
        capitalized_parts.append(capitalized)
    result = "".join(capitalized_parts)
    return result


data = json.load(open("sample.json"))
generate_class("Root", data)
kotlin_file_writer()