# Student App Access Manager
# Permission values stored as binary bits (given)
CAMERA = 1       # 0001
MICROPHONE = 2   # 0010
STORAGE = 4      # 0100

# App lists (given)
approved_apps = ["coding app", "math app", "reading app", "science app"]
restricted_apps = ["gaming app", "shopping app", "social media app"]

# Get the requested app
requested_app = input("Enter the app you want to access: ")  # TODO 1: add .lower() at the end so "Coding App" also works

print("\n--- Identity Operator Check ---")
student_age = 11   # (given)
# TODO 2a: Use "is": if type(student_age) is int, print: The student age is stored as a number.
# TODO 2b: Use "is not": if type(student_age) is not str, print: The student age is not stored as text.
if type(student_age) is int:
    print("The student age is stored as a number.")
if type(student_age) is not str:
    print("The student age is not stored as text.")

print("\n--- Membership Operator Check ---")
# TODO 3a: Use "in": if requested_app is in approved_apps, print: <app> is an approved student app.
#          Otherwise print: <app> is not an approved student app.
# TODO 3b: Use "not in": if requested_app is not in restricted_apps, print: The app is not in the restricted list.
#          Otherwise print: Access denied because the app is restricted.
if requested_app in approved_apps:
    print(f"{requested_app} is an approved student app.")
if requested_app not in restricted_apps:
    print("The app is not in the restricted list.")
else:
    print("Access denied because the app is restricted.")

print("\n--- App Permission Settings ---")
student_permissions = 0  # TODO 4a: replace 0 so it combines CAMERA and MICROPHONE with the | operator
print("Permission bits:", bin(student_permissions))  # (given)
# TODO 4b: Use &: if student_permissions & CAMERA is not zero, print: Camera permission: Enabled
# TODO 4c: Use &: do the same for MICROPHONE, print: Microphone permission: Enabled
# TODO 4d: Use &: check STORAGE. If it is on, print: Storage permission: Enabled
#          Otherwise print: Storage permission: Disabled
if student_permissions & CAMERA:
    print("Camera permission: Enabled")
if student_permissions & MICROPHONE:
    print("Microphone permission: Enabled")
if student_permissions & STORAGE:
    print("Storage permission: Enabled")
else:
    print("Storage permission: Disabled")
print("\n--- Bit Shift Demonstration ---")
print("Camera bit:", bin(CAMERA))
# TODO 5a: Print "After left shift:" and bin(CAMERA << 1)
print("After left shift:", bin(CAMERA << 1))
print("Storage bit:", bin(STORAGE))
# TODO 5b: Print "After right shift:" and bin(STORAGE >> 1)
print("After right shift:", bin(STORAGE >> 1))
print("\n--- Final Access Result ---")
# TODO 6: If requested_app is in approved_apps AND not in restricted_apps, print: Access granted to <app>
#         Otherwise print: Access denied to <app>
if requested_app in approved_apps and requested_app not in restricted_apps:
    print(f"Access granted to {requested_app}")