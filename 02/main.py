
def first_puzzle():
  total = 0
  curr_pos = "r"
  pattern = "roygbv"

  with open('input.txt', 'r') as file:
    line = file.readline().strip()
    for char in line:
      if char == curr_pos:
        total += len(pattern)
      else:
        if pattern.index(char) > pattern.index(curr_pos):
          total += pattern.index(char) - pattern.index(curr_pos)
          curr_pos = char
        if pattern.index(char) < pattern.index(curr_pos):
          total += (len(pattern) + pattern.index(char) + 1) - (pattern.index(curr_pos) + 1)
          curr_pos = char

    print(f"The robot traveled a total distance of: {total}")

def second_puzzle():
  total = 0
  pattern = "roygbv"
  has_key = []

  dict = {
    "r": 0,
    "o": 0,
    "y": 0,
    "g": 0,
    "b": 0,
    "v": 0 
  }

  with open('input.txt', 'r') as file:
    line = file.readline().strip()
    
    for char in line:
      dict[char] +=1

    count = 0
    swap = 1
    curr_pos = "r"

    while count < len(pattern):
      total += dict[curr_pos] * len(pattern)
      dict[curr_pos] = 0

      while swap < len(pattern):
        next_pos = pattern[len(pattern) - swap]

        if dict[next_pos] > 0:
          curr_pos_index = pattern.index(curr_pos)
          next_pos_index = pattern.index(next_pos)
          
          if curr_pos_index > next_pos_index:
            total += (len(pattern) + next_pos_index + 1) - (curr_pos_index + 1)

          else:
            total += next_pos_index - curr_pos_index

          curr_pos = next_pos
          dict[curr_pos] -= 1
          break
        else:
          swap += 1

      count += 1

    print(f"The robot traveled a total distance of: {total}, when the program was rearranged")

def main():
  first_puzzle()
  second_puzzle()


if __name__ == "__main__":
  main()