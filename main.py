list1=[]
with open("mail_merge_challenge/Mail+Merge+Project+Start/Mail Merge Project Start/Input/Names/invited_names.txt",'r') as invited_names:
    names = invited_names.readlines()

letter1 = []
with open("mail_merge_challenge/Mail+Merge+Project+Start/Mail Merge Project Start/Input/Letters/starting_letter.txt", mode="r") as letter:
    letter1 = letter.readlines()

for names in list1:
    list1_name = names
    for name in letter1:
        name.replace("[name]", list1_name)



print(letter1)

