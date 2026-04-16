def key_value(sentence):
    freq = {}
    for ch in sentence:
        if ch != " ":
            if ch in freq:
                freq[ch] += 1
            else:
                freq[ch] = 1
    return freq
text = "Grishma is a girl"
print("sentence:, text")
print("Character Count:", key_value(text))