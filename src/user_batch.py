def dividir_en_lotes(usuarios, tamaño_lote):
    lote = []

    for usuario in usuarios:
        lote.append(usuario)

        if len(lote) == tamaño_lote:
            yield lote
            lote = []

    if lote:
        yield lote