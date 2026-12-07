import threading

def Display(no1,no2,no3):
    print("Inside Display:",threading.get_ident())
    

def main():
    print("Inside Main:",threading.get_ident())   #11

    tobj=threading.Thread(target=Display,args=(11,12,13,))  #tuple
    
    tobj.start()


if __name__=="__main__":
    main()