from rag.embedding import embed_text, get_embedding_model


def main() -> None:
    print("Memuat model embedding...")

    model = get_embedding_model()

    print("Model berhasil dimuat.")
    print("Dimensi embedding:", model.get_embedding_dimension())

    vector = embed_text(
        "Kopi Indonesia memiliki peluang besar di pasar global."
    )

    print("Jumlah elemen vektor:", len(vector))
    print("Lima nilai awal:", vector[:5])


if __name__ == "__main__":
    main()
