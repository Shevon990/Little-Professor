import random


def main():

    score = 0
    game_level = get_level()

    for _ in range(10):

        attempt = 1

        x = generate_integer(game_level)
        y = generate_integer(game_level)

        while attempt<=3:

            try:

                ans = int(input(f"{x} + {y} = "))
                get_ans = x + y

                if ans!=get_ans:
                    print("EEE")
                    attempt+=1


                if ans==get_ans:
                    score+=1
                    break


                if attempt==4:
                    print(f"{x} + {y} = {get_ans}")
                    

            except ValueError:

                print("EEE")
                attempt +=1


    print(f"Score: {score}")



def get_level():
    while True:
        try:
            lev = int(input("Level: "))
            if lev==1 or lev==2 or lev==3:
                return lev
            else:
                continue
        except ValueError:
            continue





def generate_integer(level):
    if level==1:
        return random.randint(0,9)


    elif level==2:
        return random.randint(10,99)


    else:
        return random.randint(100,999)




if __name__ == "__main__":
    main()
