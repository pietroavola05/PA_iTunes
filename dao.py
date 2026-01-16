from database.DB_connect import DBConnect
from model.album import Album
from model.connessione import Connessione


class DAO:
    @staticmethod
    def query_esempio():
        conn = DBConnect.get_connection()

        result = []

        cursor = conn.cursor(dictionary=True)
        query = """ SELECT * FROM esempio """

        cursor.execute(query)

        for row in cursor:
            result.append(row)

        cursor.close()
        conn.close()
        return result

    @staticmethod
    def get_all_album(soglia):
        conn = DBConnect.get_connection()

        result = []

        cursor = conn.cursor(dictionary=True)
        query = """ select a.id, a.artist_id, a.title, sum(t.milliseconds)/60000 as durata
                    from album a, track t 
                    where a.id = t.album_id 
                    group by a.id, a.artist_id, a.title
                    having sum(t.milliseconds)/60000 > %s """

        cursor.execute(query, (soglia,))

        for row in cursor:
            album = Album(
                id=row['id'],
            artist_id=row['artist_id'],
            title=row['title'],
            durata = row["durata"])
            result.append(album)

        cursor.close()
        conn.close()
        return result

    @staticmethod
    def get_tratte(dict_album):
        conn = DBConnect.get_connection()

        result = []

        cursor = conn.cursor(dictionary=True)
        query = """ select LEAST(a1.id, a2.id) as ID1, GREATEST (a1.id, a2.id) as ID2
                    from album a1, album a2, track t1, track t2, playlist_track pt1, playlist_track pt2
                    where a1.id = t1.album_id and a2.id = t2.album_id 
                        and t1.id = pt1.track_id and t2.id=pt2.track_id 
                        and pt1.playlist_id = pt2.playlist_id 
                        and a1.id <> a2.id
                    group by a1.id, a2.id
                    """

        cursor.execute(query)

        for row in cursor:
            if row["ID1"] in dict_album.keys() and row["ID2"] in dict_album.keys():
                album1 = dict_album[row["ID1"]]
                album2 =  dict_album[row[("ID2")]]
                connessione = Connessione(
                    album1 = album1,
                    album2 = album2,
                )
                result.append(connessione)

        cursor.close()
        conn.close()
        return result

