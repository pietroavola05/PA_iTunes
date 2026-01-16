import flet as ft
import networkx as nx

from UI.view import View
from model.model import Model

class Controller:
    def __init__(self, view: View, model: Model):
        self._view = view
        self._model = model

    def handle_crea_grafo(self, e):
        """ Handler per gestire creazione del grafo """""
        soglia = self._view.txt_durata.value
        try:
            min_value = float(soglia)
            if min_value < 0:
                self._view.show_alert("Valore inserito è negativo")
                return
        except (ValueError, TypeError):
            self._view.show_alert("Valore numerico non valido per la durata minima dell'album")
            return

        # Costruisce il grafo filtrando le tratte con guadagno medio >= min_value
        self._model.costruisci_grafo(min_value)

        self.popola_dropdown()

        num_album = len(self._model._lista_album)
        numero_archi = nx.number_of_edges(self._model.G)

        print(num_album, numero_archi)

        self._view.lista_visualizzazione_1.controls.clear()
        self._view.lista_visualizzazione_1.controls.append(
            ft.Text(f"Grafico creato: Numero Album {num_album}, Numero Archi {numero_archi}:"))

    def popola_dropdown(self):
        self._view.dd_album.options.clear()

        albums = self._model._dict_album.values()

        if albums:
            for album in albums:
                self._view.dd_album.options.append(ft.dropdown.Option(key=album.id, text=album.title))
        else:
            self._view.show_alert("Errore nel caricamento degli album.")

        self._view.update()

    def get_selected_album(self, e):
        """ Handler per gestire la selezione dell'album dal dropdown """""

        valore_dd = e.control.value #prendere selezionato valore della dropdown che è un str!!

        try:
            id_album = int(valore_dd)
            if id_album < 0:
                self._view.show_alert("Valore inserito è negativo. Non id_album")
                return
        except (ValueError, TypeError):
            self._view.show_alert("Valore numerico non valido per la durata minima dell'album")
            return



        lunghezza_comp_connessa, durata_complessiva = self._model.componente_connessa(id_album)

        if lunghezza_comp_connessa is None:
            self._view.show_alert("Errore nella componente connessa degli album.")

        self._view.lista_visualizzazione_2.controls.clear()
        self._view.lista_visualizzazione_2.controls.append(
            ft.Text(f"Componente connessa ad album {id_album}: {lunghezza_comp_connessa}"))
        self._view.lista_visualizzazione_2.controls.append(
            ft.Text(f"Durata della componente connessa ad album {id_album}: {durata_complessiva:.2f}"))

        self._view.update()


    def handle_get_set_album(self, e):
        """ Handler per gestire il problema ricorsivo di ricerca del set di album """""
        valore = self._view.txt_durata_totale.value

        try:
            durata_complessiva = float(valore)
            if durata_complessiva < 0:
                self._view.show_alert("Valore inserito è negativo")
                return
        except (ValueError, TypeError):
            self._view.show_alert("Valore numerico non valido per la durata_complessiva")
            return

        costo_complessivo, lista_sequenza = self._model.ricerca_percorso(durata_complessiva)
        self._view.lista_visualizzazione_3.controls.clear()

        if lista_sequenza:
            self._view.lista_visualizzazione_3.controls.append(
                ft.Text(f"Set trovato:"))

            for album in lista_sequenza:

                testo = f"- {album}"
                self._view.lista_visualizzazione_3.controls.append(ft.Text(testo))

            self._view.lista_visualizzazione_3.controls.append(
                ft.Text(f"\nCosto Totale: {costo_complessivo:.2f}, Numero Album {len(lista_sequenza)}"))

        else:
            self._view.lista_visualizzazione_3.controls.append(
                ft.Text("Nessun cammino valido trovato."))

        self._view.page.update()