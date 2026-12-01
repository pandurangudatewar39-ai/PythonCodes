import threading

def Display(no):
    print("Inside Display:",threading.get_ident())
    

def main():
    print("Inside Main:",threading.get_ident())   #11

    tobj=threading.Thread(target=Display,args=(11,))  #tuple
    
    tobj.start()


if __name__=="__main__":
    main()