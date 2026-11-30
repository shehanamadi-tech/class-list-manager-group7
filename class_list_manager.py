# Class List Manager - Group 7
# MIS 211 Bonus Assignment (GitHub Teamwork)
names = ["Sara", "Noura", "Lama", "Reem", "Amal", "Lama"]
# ===== Each student adds her function BELOW this line =====
# Written by: Shehana Almadi
def search_name(names, name):
 for student in names:
     if student == name:
       return True
 return False

# Written by: Lena Alsuhaili
def sort_names(names):
    sorted_list = sorted(names)
    return sorted_list

# Written by: Rose Alsubaie 
def count_names(names):
    count = 0
    for name in names:
        count = count + 1
    return count
 
 # Written by: Manar Alharbi
def to_upper(names):
    new_names = []
    for name in names:
        new_names.append(name.upper())
    return new_names

# Written by: Sarah Alosaimi
def names_starting_with(names, letter):
    result = []
    for name in names:
        if name.startswith(letter):
            result.append(name)
    return result
def main():
 print("Welcome to the Class List Manager!")
 print("Class list:", names)
 # Each student calls her function here, for example:
 # print("Number of names:", count_names(names))
 print("Search result:", search_name(names, "Lama"))
 print("Sorted names:", sort_names(names))
 print("Number of names:", count_names(names))
 print("Names in uppercase:", to_upper(names))
 print("Names starting with L:", names_starting_with(names, "L"))
main()

