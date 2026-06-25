import re

file = open(
    "emails.txt",
    "r"
)

content = file.read()

emails = re.findall(
    r'\S+@\S+',
    content
)

save = open(
    "extracted.txt",
    "w"
)

for email in emails:

    save.write(
        email + "\n"
    )

file.close()

save.close()

print(
    "Emails Extracted Successfully"
)