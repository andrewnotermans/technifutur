def main():
    euros = euros_to_float(input("Combien coûte le repas ? "))
    percent = percent_to_float(input("Quel pourcentage de pourboire ? "))
    tip = euros * percent
    print(f"Laissez {tip:.2f} €")

def euros_to_float(d):
# TODO : supprimer le symbole '€' ou '$' et convertir en float
  return float(d.replace("€", "").replace("$", ""))

def percent_to_float(p):
# TODO : supprimer le symbole '%' et convertir en float (ex: "15%" > 0.15)
    return float(p.replace("%", ""))/100

if __name__ == "__main__":
    main()