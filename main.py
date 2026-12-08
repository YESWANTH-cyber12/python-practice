file = open("login_logs.txt", "r")

users = []

for line in file:
    if "FAILED" in line:
        name = line.split()[0]

        if name not in users:
            users.append(name)

file.close()

report = open("report.txt", "w")

report.write("SUSPICIOUS ACTIVITY REPORT\n")
report.write("-------------------------\n")

for name in users:
    count = 0

    file = open("login_logs.txt", "r")

    for line in file:
        if name == line.split()[0] and "FAILED" in line:
            count = count + 1

    file.close()

    if count >= 2:
        report.write(name + " = " + str(count) + "\n")

report.close()

print("Report generated successfully!")


