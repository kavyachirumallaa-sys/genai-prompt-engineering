def chunk_text(text, chunk_size, overlap):
    if chunk_size <= 0:
        raise ValueError("Chunk size must be positive")

    if overlap < 0 or overlap >= chunk_size:
        raise ValueError(
            "Overlap must be non-negative and smaller than chunk size"
        )

    words = text.split()
    chunks = []
    step = chunk_size - overlap

    for i in range(0, len(words), step):
        chunk = words[i:i + chunk_size]
        chunk = " ".join(chunk)
        chunks.append(chunk)

        if i + chunk_size >= len(words):
            break

    return chunks


def main():
    try:
        text = input("Enter text: ")

        if not text.strip():
            raise ValueError("Text cannot be empty")

        chunk_size = int(input("Enter chunk size: "))
        overlap = int(input("Enter overlap: "))

        result = chunk_text(text, chunk_size, overlap)

        print("\nTotal words:", len(text.split()))
        print("Chunk size:", chunk_size)
        print("Overlap:", overlap)
        print("Step size:", chunk_size - overlap)
        print("Total chunks:", len(result))

        print("\nGenerated chunks:")

        for i, chunk in enumerate(result, 1):
            print(f"Chunk {i}: {chunk}")

    except ValueError as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()