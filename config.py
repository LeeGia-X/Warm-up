TEXT_FILE = 'text.txt'
ENCODING = 'utf8'
CHUNK_SIZE = 500
OVERLAP = 50
EMBED_MODEL_NAME = 'all-MiniLM-L6-v2'
OPENAI_MODEL = 'gpt-3.5-turbo'
TEMPERATURE = 0.2        # Lower = focused/deterministic, Higher = creative/divergent
MAX_TOKENS = 500          # Max tokens in response (not including input prompt)
TOP_P = 0.1              # Alternative to temperature, usually kept at 1
TOP_K = 5                # Most likely next tokens are considered
FREQUENCY_PENALTY = 0    # Range -2.0 to 2.0, more = less repetition
PRESENCE_PENALTY = 0     # Range -2.0 to 2.0, more = more new topics
STOP = None