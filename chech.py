while True:
    try:
        while True:
            pc = int(input(" 1.Rock \n 2.Paper \n 3.Scissors"))
            if pc == 1 or pc == 2 or pc ==3:
                break
            else:
                print("Invalid")
        break
    except ValueError:
        print("Invalid")
