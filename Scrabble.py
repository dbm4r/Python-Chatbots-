# Define the list of letters and their corresponding Scrabble point values
letters = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M",
           "N", "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z"]
points = [1, 3, 3, 2, 1, 4, 2, 4, 1, 8, 5, 1, 3,
          4, 1, 3, 10, 1, 1, 1, 1, 4, 4, 8, 4, 10]

# Create a dictionary that maps both uppercase and lowercase letters to their points
letter_to_points = {letter: point for letter, point in zip(letters, points)}
letter_to_points.update({letter.lower(): point for letter, point in zip(letters, points)})

# Add blank tile (space) worth 0 points
letter_to_points[" "] = 0

# Define a function to calculate the score of a given word
def score_word(word):
    point_total = 0
    for letter in word:
        point_total += letter_to_points.get(letter, 0)  # .get handles missing letters safely
    return point_total

# Test the scoring function
brownie_points = score_word("BROWNIE")
print("Score for 'BROWNIE':", brownie_points)

# Dictionary of players and the words they have played
player_to_words = {
    "player1": ["BLUE", "TENNIS", "EXIT"],
    "wordNerd": ["EARTH", "EYES", "MACHINE"],
    "Lexi Con": ["ERASER", "BELLY", "HUSKY"],
    "Prof Reader": ["ZAP", "COMA", "PERIOD"]
}

# Dictionary to store each player's total points
player_to_points = {}

# Loop through each player and their list of words
for player, words in player_to_words.items():
    player_points = 0
    for word in words:
        player_points += score_word(word)  # Add the score of each word to the player's total
    player_to_points[player] = player_points  # Store total points in player_to_points

# Print the current score standings
print("\nCurrent Standings:")
print(player_to_points)

# Define a function to play a new word for a player
def play_word(player, word):
    if player in player_to_words:
        player_to_words[player].append(word)
    else:
        player_to_words[player] = [word]

# Define a function to update all player scores
def update_point_totals():
    for player, words in player_to_words.items():
        player_points = 0
        for word in words:
            player_points += score_word(word)
        player_to_points[player] = player_points

# Example usage of play_word and updating scores
play_word("player1", "QUIZ")
update_point_totals()

print("\nUpdated Standings After player1 played 'QUIZ':")
print(player_to_points)

