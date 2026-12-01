# RollNo : 92600584105
# Name   : Arjun Sharma

print("Welcome to AI Chatbot !")
print("Type 'bye' to exit\n")

while True:
    user = input("You : ").lower()
    
    if "hello" in user:
        print ("Bot : Hello ! How are You?\n")
    
    elif "fine" in user:
        print ("Bot : Great... to hear that. How can i help you?\n")
    
    elif "which course?" in user:
        print ("Bot : You have selected AI Course.\n")
    
    elif "language" in user:
        print ("Bot : Python programming is good for AI subject.\n")
    
    elif "python" in user:
        print ("Bot : Python is great programming langauge.\n")
        
    elif "what is my name?" in user:
        print ("Bot : Your Name is Ravi.\n")  
         
    elif "python" in user:
        print ("Bot : Python is great programming langauge.\n")
        
    elif "where is located Marwadi University?" in user:
         print ("Bot : MU is located in Rajkot.\n")
         
    elif "what is a MCA fees in Marwadi University?" in user:
         print ("Bot : Its 65000 per sem.\n")
         
    elif "You Know me?" in user:
         print ("Bot : Yes You are a biological Human.\n")
    
    elif user == "bye":
        print ("Bot : Goodbye...! Have a great day...!\n")
        break
    
    else:
        print ("Bot : Sorry, I did not understand your question !\n")