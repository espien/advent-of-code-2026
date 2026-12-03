def first_puzzle():
  width = 0
  height = 0
  squares = 0

  map = []

  with open('input.txt', 'r') as file:
    for line in file:
      stripped_line = line.strip()
      line_array = []
      for char in stripped_line:
        if char == '#':
          line_array.append(1)
        else:
          line_array.append(0)
      map.append(line_array)
    
    for idx in range(len(map)):
      for jdx in range(idx + 1, len(map)):
        shared_cols = []
        for i in range(len(map[idx])):
          if map[idx][i] == map[jdx][i] and map[idx][i] == 1:
            shared_cols.append(i)
        if len(shared_cols) > 0:
          for a in range(len(shared_cols)):
            for b in range(a + 1, len(shared_cols)):
              left = shared_cols[a]
              right = shared_cols[b]

              width = right - left
        
              height = jdx - idx

              if jdx - idx == width:
                squares += 1
            
    
    print(f"Amount of squares is: {squares}")

def second_puzzle():
  print("N/A")

def main():
  first_puzzle()
  second_puzzle()

if __name__ == "__main__":
  main()