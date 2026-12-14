import networkx as nx
from database.dao import DAO
from model.rotta import Rotta


class Model:
    def __init__(self):
        """Definire le strutture dati utili"""
        self._nodes = None
        self._edges = None
        self.G = nx.Graph()

    def build_weighted_graph(self, year: int):
        """
        Costruisce il grafo pesato dei magazzini considerando solo le rotte con campo `anno` <= year passato
        come argomento.
        Il peso del grafo è dato dal prodotto "distanza * fattore_strada"
        """
        insieme_magazzini=set()
        rotte=DAO.get_rotte()
        for rotta in rotte:
            if rotta.anno <= year:
                insieme_magazzini.add(rotta.id_magazzino1)
                insieme_magazzini.add(rotta.id_magazzino2)
                self.G.add_nodes_from(insieme_magazzini)
                if rotta.tipo_strada == "autostrada":
                    fattore_strada= 1
                elif rotta.tipo_strada == "statale":
                    fattore_strada= 1.5
                else:
                    fattore_strada= 2
                self.G.add_edge(rotta.id_magazzino1, rotta.id_magazzino2, weight=fattore_strada*float(rotta.distanza))



    def get_edges_weight_min_max(self):
        """
        Restituisce min e max peso degli archi nel grafo
        :return: il peso minimo degli archi nel grafo
        :return: il peso massimo degli archi nel grafo
        """
        weights = [data['weight'] for _, _, data in self.G.edges(data=True)]
        if not weights:
            return None, None
        return min(weights), max(weights)



    def count_edges_by_threshold(self, soglia):
        """
        Conta il numero di archi con peso < soglia e > soglia
        :param soglia: soglia da considerare nel conteggio degli archi
        :return minori: archi con peso < soglia
        :return maggiori: archi con peso > soglia
        """
        minori = 0
        maggiori = 0
        for _, _, dati in self.G.edges(data=True):
            peso = dati.get("weight")
            if peso is None:
                continue
            if peso < soglia:
                minori += 1
            elif peso > soglia:
                maggiori += 1
        return minori, maggiori

    """Implementare la parte di ricerca del cammino minimo"""
    # TODO
