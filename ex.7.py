def custom_encoder(text):
    reference_string = 'abcdefghijklmnopqrstuvwxyz'
    result = []

    for ch in text:
        index = reference_string.find(ch)
        result.append(index)

    return result