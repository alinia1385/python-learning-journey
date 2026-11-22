def smart_number_filter(limit):
    
    for i in range(1, limit + 1):
        
        if i % 5 == 0:
            continue
            
     
        if i % 3 == 0:
            print(i)
            
       
        if i == 42:
            break

def main():
    
        limit = 50
        smart_number_filter(limit)


if __name__ == "__main__":
    main()
