from database.dao import DAO
import networkx as nx

class Model:
    def __init__(self):
        self._nodes = None
        self._edges = None
        self.G = nx.Graph()

        self._soglia = -1


    def costruisci_grafo(self, valore_soglia):
        """
        Costruisce il grafo (self.G) inserendo tutti gli album (i nodi) presenti filtrando per soglia
        """
        self._soglia = valore_soglia
        self._lista_album = DAO.get_all_album(self._soglia)

        self._dict_album = {}
        for album in self._lista_album:
                self._dict_album[album.id] = album

        self.G.clear()

        self._lista_connessioni = DAO.get_tratte(self._dict_album)

        self.G.add_nodes_from(self._dict_album.values())

        for connessione in self._lista_connessioni:
                self.G.add_edge(connessione.album1, connessione.album2)

        print(self.G.number_of_nodes())
        print(self.G.number_of_edges())

    def componente_connessa(self, id_album):

        self._nodo_cercato = None
        nodo_cercato = None

        for id in self._dict_album.keys():
            if id == id_album:
                nodo_cercato = self._dict_album[id]
                self._nodo_cercato = nodo_cercato

        if self._nodo_cercato is None:
             return None, None

        self._componente_connessa_nodo = list(nx.node_connected_component(self.G, self._nodo_cercato))

        durata_componente_connessa = 0

        for nodo in self._componente_connessa_nodo:
            durata_componente_connessa += nodo.durata

        return len(self._componente_connessa_nodo), durata_componente_connessa

    def ricerca_percorso(self, peso_soglia):

        self._peso_complessivo = 0
        self._sequenza_minima = []
        self._soglia_massima = peso_soglia

        self._peso_soglia = peso_soglia


        peso_corrente = self._nodo_cercato.durata
        sequenza_parziale = []
        sequenza_parziale.append(self._nodo_cercato)

        self._ricorsione(peso_corrente, sequenza_parziale)

        return self._peso_complessivo, self._sequenza_minima

    def _ricorsione(self,peso_corrente, sequenza_parziale):

        if peso_corrente >= self._soglia_massima:
            return

        #aggiorno i le variabili capo
        #Massimo numero possibili di archi con una durata (peso) massima < soglia
        if (len(sequenza_parziale) > len(self._sequenza_minima) or
            (len(sequenza_parziale) == len(self._sequenza_minima)
            and peso_corrente > self._peso_complessivo)):

            self._peso_complessivo = peso_corrente
            self._sequenza_minima = list(sequenza_parziale)

        for nodo in self._componente_connessa_nodo:
            if nodo not in sequenza_parziale:
                sequenza_parziale.append(nodo)
                nuovo_peso = peso_corrente + nodo.durata

                self._ricorsione(nuovo_peso, sequenza_parziale)
                sequenza_parziale.pop()

        return





