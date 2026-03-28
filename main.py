from todo import add_task, list_tasks

add_task("Initial task by A")
add_task("B: test push")

tasks = list_tasks()
for t in tasks:
    print(t)

print("Hi there!!!!!!!!!")
print("Run by A")
