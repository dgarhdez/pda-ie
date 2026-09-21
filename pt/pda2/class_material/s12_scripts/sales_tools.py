def total_sales(amounts):
    return sum(amounts)

def average_sales(amounts):
    return sum(amounts) / len(amounts)

def main():
    list_num = [1, 2, 3]
    print(total_sales(list_num))
    print(average_sales(list_num))

print(__name__)

if __name__ == '__main__': # if this script is run from the terminal
    main()
