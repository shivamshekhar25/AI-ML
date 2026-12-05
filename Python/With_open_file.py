with open("data.txt","r") as f:   # With keyword use file open after automatically closed file
    data=f.read()
    print(data)
    print(len(data))  
    