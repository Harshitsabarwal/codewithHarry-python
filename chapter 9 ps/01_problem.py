f = open("poem.txt")
content = f.read()
if("twinkal" in content):
    print("The word twinkal is present in the cntent")

else:
    print(" not present")

f.close()
