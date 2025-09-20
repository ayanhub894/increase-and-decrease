def increase_and_decrease(x, y): 
    if  x < 1 or x > y: 
        return 
    print(x) 
    
    increase_and_decrease(x - 1, y)  

    
    print(x) 

number = int(input("Enter a number: "))  

increase_and_decrease(number, number)  



 

