# ========================================
# Welcome to the Duke AI Madlib Generator!
# ========================================
# This is your challenge:
# - Add ONE word to ANY/EACH of the lists below
# - OR create your own list (e.g., emotions, gadgets)
# - Make sure the sentence at the bottom uses your new word or category
# - Then commit your changes and open a pull request!

# Feel free to add a new adjective!
adjectives = ["brilliant", "overcaffeinated", "dedicated"]

# Add a new type of noun (people, AI terms, Duke references, etc.)
nouns = ["data scientist", "Blue Devil", "AI engineer"]

# Add a verb related to coding, AI, or something fun!
verbs = ["debugged", "fine-tuned", "designed"]

# Add a cool or recognizable Duke location or tech space
places = ["Co-Lab", "Perkins Library", "Engineering Building"]

# Add your favorite tool, framework, or AI-related software
tools = ["TensorFlow", "GitHub Copilot", "Terraform"]

# Select the last item from each list to use my chosen words in the final sentence
adj = adjectives[-1]
noun = nouns[-1]
verb = verbs[-1]
place = places[-1]
tool = tools[-1]

# Final Madlib sentence – feel free to update this if you add a new category!
print(f"At the {place}, a {adj} {noun} {verb} an AI model using {tool}.")
