#FInd the text file in python word exitst or not

data=True
word="python"
line=1
with open("raw_inform.txt","r") as f:
    while data:
        data=f.readline()
        if(word in data):
            print( f"python word is exixsting at line {line}")
            break
        else:
            print(f"Not Exist word:{word} in line {line}")

        line+=1