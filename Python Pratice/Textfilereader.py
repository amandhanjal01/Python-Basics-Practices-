userinput = input("which file you want to read")

def read_file (filename):
    try:
        f = open(filename , "r") as file:
        content = f.read()
        print(content)
        return content
    
    except:
        print("file not found")
        



   

