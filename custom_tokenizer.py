import re

class CustomTokenizer:
    def __init__(self):
        # Dictionary to store unique words and their corresponding IDs
        self.vocabulary = {}
        # Counter to assign the next available unique ID
        self.next_id = 1

    def tokenize_and_encode(self, text: str):
        # 1. Clean the text: convert to lowercase and remove punctuation
        text_lower = text.lower()
        text_clean = re.sub(r'[^\w\s]', '', text_lower)
        
        # 2. Split the text into individual tokens (words)
        tokens = text_clean.split()
        
        # 3. Process tokens and build the vocabulary
        encoded_ids = []
        for token in tokens:
            # If the word is completely new, add it to the vocabulary
            if token not in self.vocabulary:
                self.vocabulary[token] = self.next_id
                self.next_id += 1
            
            # Append the ID (whether it's newly created or already existed)
            encoded_ids.append(self.vocabulary[token])
            
        return tokens, encoded_ids


# --- Testing the Tokenizer ---
if __name__ == "__main__":
    # Initialize our stateful tokenizer
    tokenizer = CustomTokenizer()
    
    # The first text block
    text1 = "This is a test. This test is simple."
    tokens1, ids1 = tokenizer.tokenize_and_encode(text1)
    
    print("=== First Text Processing ===")
    print(f"Raw Text:   '{text1}'")
    print(f"Tokens:     {tokens1}")
    print(f"Encoded ID: {ids1}")
    print(f"Vocabulary: {tokenizer.vocabulary}\n")
    
    # Process a second text block to prove the vocabulary remembers old words 
    # and continues counting up for new ones
    text2 = "A simple test can be powerful."
    tokens2, ids2 = tokenizer.tokenize_and_encode(text2)
    
    print("=== Second Text Processing (Dynamic Update) ===")
    print(f"Raw Text:   '{text2}'")
    print(f"Tokens:     {tokens2}")
    print(f"Encoded ID: {ids2}")
    print(f"Vocabulary: {tokenizer.vocabulary}")