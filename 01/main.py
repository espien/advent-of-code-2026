def main():
  N = 3
  top_three_answer = 1
  least_three_answer = 1
  dict = {}

  with open('input.txt', 'r') as file:
    for line in file:
      stripped = line.strip()

      if(stripped in dict.keys()):
        dict[stripped] += 1
      else:
        dict[stripped] = 1
    
    top_three = {}
    for key in sorted(dict, dict.get, reverse=True)[:N]:
      top_three[key] = dict[key]
    
    for key in top_three.keys():
      top_three_answer *= int(key)

    # Shorthand version with lambda
    least_three = {key: dict[key] for key in sorted(dict, key=lambda k: dict[k], reverse=False)[:N]}

    for key in least_three.keys():
      least_three_answer *= int(key)

    print(f"Three MOST common values multiplied together is: {top_three_answer}")
    print(f"Three LEAST common values multiplied together is: {least_three_answer}")

if __name__ == "__main__":
  main()