def main():
    
    while True:
        time = input("Quelle heure est-il? ")
        try:

            time_float = (convert(time))
            break
        except ValueError:
            print("L'heure n'est pas valide (format attendu : HH:MM)")
    # print(time_float)
    print(meal_time(time_float))

        

def convert(time: str) -> float:
    time_array = time.split(":")
    # h = int(time_array[0])
    # m = int(time_array[1])
    for i in range(len(time_array)):
        time_array[i] = int(time_array[i])
            
    if not (0 < time_array[0] <= 23 and 0 < time_array[1] <= 59):
        raise ValueError(f"Heure hors limites : {time}")
    
    
    return (time_array[0] + round(time_array[1]/60,2))

def meal_time(time: float):
    if  (7 <= time <= 8):
        return "Petit déjeuner"
    elif (12 <= time <= 13):
        return "Déjeuner"
    elif (18 <= time <= 19):
        return "Diner"
    else:
        return "Ce n'est pas l'heure de manger. Retourne dormir ou travailler!"
    
if __name__ == "__main__":
    main()