class Sort:
    def bubble_sort(self, lista, ascendente=True):

        for i in range(len(lista)):
            for j in range(len(lista) - i - 1):

                if ascendente:
                    if lista[j] > lista[j + 1]:
                        aux = lista[j]
                        lista[j] = lista[j + 1]
                        lista[j + 1] = aux

                else:
                    if lista[j] < lista[j + 1]:
                        aux = lista[j]
                        lista[j] = lista[j + 1]
                        lista[j + 1] = aux

        return lista